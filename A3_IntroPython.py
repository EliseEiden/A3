#Basic Calcultations
print(2 + 2)
print(10 * 5)
print((100 - 30) / 2)

#Calculate Area
area = 100
buffer_distance = 30
new_area = area + buffer_distance
new_area

county = "Beltrami"
population = 47000
print(county, ":", population)

import arcpy
arcpy.env.workspace

fc = "dtl_cnty"
fields = ["NAME", "POPULATION"] 
with arcpy.da.SearchCursor(fc, fields) as cursor:
    for row in cursor:
        print(row)

with arcpy.da.SearchCursor(fc, fields) as cursor:
    for name, pop in cursor:
        if pop > 50000:
            print(name, pop)


