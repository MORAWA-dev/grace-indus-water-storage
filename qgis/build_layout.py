"""Create a QGIS project and publication map from the project's verified exports.

Run in the QGIS Python console with ROOT set to the extracted qgis directory.
"""
from pathlib import Path
from qgis.core import *
from qgis.PyQt.QtGui import QColor, QFont
from qgis.PyQt.QtCore import Qt

ROOT = Path(__file__).resolve().parent
app = QgsApplication.instance()
if app is None:
    app = QgsApplication([], False)
    app.setPrefixPath("/Applications/QGIS.app/Contents/Resources/qgis", True)
    app.initQgis()
assert (ROOT / "study_area.gpkg").is_file()
assert (ROOT / "indus_srtm_1km.tif").is_file()
project = QgsProject.instance()
project.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))

from osgeo import gdal
masked_path = ROOT / "indus_srtm_masked.tif"
if not masked_path.exists():
    ds = gdal.Warp(str(masked_path), str(ROOT / "indus_srtm_1km.tif"),
        cutlineDSName=str(ROOT / "study_area.gpkg"), cutlineWhere="basin = 'indus'",
        dstNodata=-9999, outputType=gdal.GDT_Int16, creationOptions=["COMPRESS=LZW"])
    assert ds is not None
    ds = None
dem = QgsRasterLayer(str(masked_path), "SRTM elevation (m)")
assert dem.isValid()
shader = QgsColorRampShader(0, 8500)
shader.setColorRampType(QgsColorRampShader.Interpolated)
stops = [(0,"#447f67"),(500,"#91b27c"),(1500,"#d7d4a5"),(3000,"#c49a68"),(4500,"#9a795e"),(6000,"#c5b9ad"),(8500,"#f7f4ef")]
shader.setColorRampItemList([QgsColorRampShader.ColorRampItem(v,QColor(c),str(v)) for v,c in stops])
rs = QgsRasterShader(0,8500)
rs.setRasterShaderFunction(shader)
renderer = QgsSingleBandPseudoColorRenderer(dem.dataProvider(),1,rs)
renderer.setClassificationMin(0)
renderer.setClassificationMax(8500)
dem.setRenderer(renderer)
project.addMapLayer(dem)

def basin(value, title, color, width):
    layer = QgsVectorLayer(str(ROOT / "study_area.gpkg")+"|layername=basins",title,"ogr")
    assert layer.isValid()
    layer.setSubsetString(f'"basin" = \'{value}\'')
    layer.renderer().setSymbol(QgsFillSymbol.createSimple({"style":"no","outline_color":color,"outline_width":str(width)}))
    project.addMapLayer(layer)
    return layer

indus = basin("indus","Indus boundary","#263a43",0.55)
upper = basin("upper_indus","Upper Indus boundary","#225c9a",0.9)
outlet = QgsVectorLayer("Point?crs=EPSG:4326&field=name:string","Tarbela outlet approximation","memory")
feature = QgsFeature(outlet.fields())
feature.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(72.70,34.12)))
feature.setAttributes(["Tarbela outlet"])
outlet.dataProvider().addFeatures([feature])
outlet.updateExtents()
outlet_path = ROOT / "outlet.gpkg"
opts = QgsVectorFileWriter.SaveVectorOptions()
opts.driverName = "GPKG"
opts.layerName = "outlet"
if not outlet_path.exists():
    result = QgsVectorFileWriter.writeAsVectorFormatV3(outlet,str(outlet_path),project.transformContext(),opts)
    assert result[0] == QgsVectorFileWriter.NoError, result
outlet = QgsVectorLayer(str(outlet_path)+"|layername=outlet","Tarbela outlet approximation","ogr")
assert outlet.isValid()
outlet.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))
outlet.renderer().setSymbol(QgsMarkerSymbol.createSimple({"name":"circle","color":"#b52e2d","outline_color":"white","outline_width":"0.3","size":"3"}))
project.addMapLayer(outlet)

layout = QgsPrintLayout(project)
layout.initializeDefaults()
layout.setName("Upper Indus elevation and study area")
layout.pageCollection().pages()[0].setPageSize("A4",QgsLayoutItemPage.Landscape)
layout.renderContext().setDpi(300)

def place(item,x,y,w,h):
    layout.addLayoutItem(item)
    item.attemptMove(QgsLayoutPoint(x,y))
    item.attemptResize(QgsLayoutSize(w,h))
    return item

def label(s,x,y,w,h,size=9,bold=False,color="#20323b"):
    item=QgsLayoutItemLabel(layout)
    item.setText(s)
    font=QFont("Helvetica",size)
    font.setBold(bold)
    item.setFont(font)
    item.setFontColor(QColor(color))
    item.setMargin(0)
    return place(item,x,y,w,h)

label("Topography and study area of the Upper Indus Basin",12,8,275,12,17,True)
label("HydroBASINS level 7 • Tarbela upstream catchment • SRTM elevation",12,20,275,7,9)
map_item=place(QgsLayoutItemMap(layout),12,30,192,160)
map_item.setCrs(project.crs())
map_item.setLayers([outlet,upper,indus,dem])
map_item.setKeepLayerSet(True)
extent=QgsRectangle(dem.extent())
assert not extent.isEmpty() and extent.width() > 0 and extent.height() > 0
extent.scale(1.08)
map_item.zoomToExtent(extent)
map_item.setFrameEnabled(True)
grid=map_item.grid()
grid.setEnabled(True)
grid.setIntervalX(2)
grid.setIntervalY(2)
grid.setLineSymbol(QgsLineSymbol.createSimple({"line_color":"#7a8993","line_width":"0.15","line_style":"dot"}))
grid.setAnnotationEnabled(True)
grid.setAnnotationFormat(QgsLayoutItemMapGrid.Decimal)
grid.setAnnotationPrecision(0)
label("↑ N",16,32,18,12,12,True)
scale=QgsLayoutItemScaleBar(layout)
scale.setStyle("Single Box")
scale.setLinkedMap(map_item)
scale.applyDefaultSize()
scale.setUnits(Qgis.DistanceUnit.Kilometers)
scale.setUnitsPerSegment(100)
scale.setNumberOfSegments(3)
scale.setNumberOfSegmentsLeft(0)
scale.setUnitLabel("km")
place(scale,134,171,60,8)
label("Study area",213,33,70,8,12,True)
label("Upper Indus: 208,285 km²\nIndus: 864,625 km²\nOutlet: 72.70°E, 34.12°N",213,44,72,22,9)
legend=QgsLayoutItemLegend(layout)
legend.setTitle("Map layers")
legend.setLinkedMap(map_item)
legend.setAutoUpdateModel(False)
root=legend.model().rootGroup()
root.removeAllChildren()
for layer in [outlet,upper,indus,dem]:
    root.addLayer(layer)
place(legend,213,70,70,100)
label("Sources: HydroBASINS v1; NASA SRTM 1 km.\nWGS 84 geographic CRS. Outlet approximated\nby level-7 polygon; not a surveyed boundary.",213,171,75,25,8)
label("Ibrahim Kabore | Independent research | 2026",12,196,270,7,8)
project.layoutManager().addLayout(layout)
project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(extent,project.crs()))
project.setFileName(str(ROOT/"upper_indus_study_area.qgz"))
assert project.write()
exporter=QgsLayoutExporter(layout)
image_settings=QgsLayoutExporter.ImageExportSettings()
image_settings.dpi=300
assert exporter.exportToImage(str(ROOT/"upper_indus_elevation_map.png"),image_settings)==QgsLayoutExporter.Success
assert exporter.exportToPdf(str(ROOT/"upper_indus_elevation_map.pdf"),QgsLayoutExporter.PdfExportSettings())==QgsLayoutExporter.Success
print("Saved QGIS project, PNG and PDF.")
