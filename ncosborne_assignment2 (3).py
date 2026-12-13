
def hawkid():
    return(["Nina Osborne", "ncosborne"])

###################################################################### 
# Problem 1 (10 Points)
#
# This function reads all the feature classes in a workspace (folder or geodatabase) and
# prints the name of each feature class and the geometry type of that feature class in the following format:
# 'states is a point feature class'

###################################################################### 
import arcpy #To use, simply call function after specifing the location of your workspace
def printFeatureClassNames(workspace):
    try: #Problem: the workspace doesnt exist
        if not arcpy.Exists(workspace): #This sees if the workspace exists (is accessible)
            raise ValueError(f'The workspace {workspace} does not exist. Recheck your path.') #A common problem is needing two \\ in the path.
            
        arcpy.env.workspace = workspace
        arcpy.env.overwriteOutput = True
        featureclasses = arcpy.ListFeatureClasses() #Tell the program what the featureclasses are.

    #Problem: the folder you specified is empty and has no feature classes
        if not featureclasses: #If this past step yielded nothing, act further.
            raise ValueError(f'No feature classes exist in "{workspace}". Recheck which folder holds the data.')

    #Here we will loop through the featureclasses found in the workspace
    #If the featureclass is described as the shapetype we want, it will print what the type is
    #If it does not, it will print that it is an atypical (or just not what we are looking for) type. 
        for f in featureclasses:
            desc = arcpy.Describe(f)
            if desc.ShapeType == 'Point':
                print(f'{f} is a point feature class')
            elif desc.ShapeType == 'Polyline':
                print(f'{f} is a line feature class')
            elif desc.ShapeType == 'Polygon':
                print(f'{f} is a polygon feature class')
            else:
                print(f'{f} is a different feature class type.')

    except ValueError as e:
            print(f'Error {e}')
     #To test, you'd make something like this:
    #folder = your folder path (mine is "C\\Users\\ninao\\Downloads\\hw2\\hw2.gdb IF your workspace is not already set as the folder you have data from
    #printFeatureClassNames(myfolder)
###################################################################### 
# Problem 2 (20 Points)
#
# This function reads all the attribute names in a feature class or shape file and
# prints the name of each attribute name and its type (e.g., integer, float, double)
# only if it is a numerical type

###################################################################### 
import arcpy
def printNumericalFieldNames(inputFc, workspace):
    try: #Problem: incorrect workspace
        if not arcpy.Exists(workspace):
            raise ValueError(f'{workspace} does not exist. Recheck your path.')
            
        arcpy.env.workspace = workspace
        arcpy.env.overwriteOutput = True

        if not arcpy.Exists(inputFc): #Problem: missing part of the function
            raise ValueError(f'"{inputFc}" was not found in {workspace}.')

    #Make a list to define what the numerical values we will look for next look like
    #This allows you to use this list as a comparison against all of the other values as the program loops through
    #If you wanted to look for anything but numerical values, you could change this list or change the loop
        numbertype = ['SmallInteger', 'Integer', 'BigInteger', 'Single', 'Double']
        field = arcpy.ListFields(inputFc)

    #This will loop through the fields that were gleaned from the input featureclass. 
        for c in field:
            if c.type in numbertype:
                print(f'Attribute {c.name} is type {c.type}')
                #The next step is just to tell the user the field, instead of completely leaving it out, as this can be misleading as to what exists in the dataset.
                #It can also be easily removed to only produce information about the numerical attributes.
            else:
                print(f'Attribute {c.name} is non-numerical.') 
     
    except ValueError as e:
            print(f'Error {e}')
    except arcpy.ExecuteError: #Problem: an arcpy tool itself fails (ex. ListFields cannot read the file)
            print(f'ArcPy tool error: {arcpy.GetMessages(2)}')
    except Exception as e: #Problem: anything else unexpected
            print(f'Unexpected error: {e}')
#When you call the function, you can tell the function the name of the file, or the full filepath
#The code will tell you if the name is not enough, because the file exists outside of the workspace

###################################################################### 
# Problem 3 (30 Points)
#
# Given a geodatabase with feature classes, and shape type (point, line or polygon) and an output geodatabase:
# this function creates a new geodatabase and copying only the feature classes with the given shape type into the new geodatabase

###################################################################### 
import arcpy
import os
def exportFeatureClassesByShapeType(input_geodatabase, shapeType, output_geodatabase):
    try:
        if not arcpy.Exists(input_geodatabase): #Problem #1: the user typed the wrong database name
            raise ValueError(f'"{input_geodatabase}" does not exist.')

        arcpy.env.workspace = input_geodatabase
        arcpy.env.overwriteOutput = True

        #Variations of user input
        if shapeType in ['point', 'polyline', 'polygon']:
            print (f'Please pay attention to case. {shapeType} begins with a capital letter. The code will proceed.')
        correctshape = {'point': 'Point', 'line': 'Polyline', 'polyline': 'Polyline', 'polygon': 'Polygon'}
        arcShape = correctshape[shapeType.lower()]
        
        #Variations of user input
        if shapeType in ['line', 'Line']:
            print(f'{shapeType} is not the correct term for Polyline. Polyline is used instead.')

        #this will create the output gdb if the user did not create it already.
        #If the user input a gdb that does not exist, that input can be split into its head and tail to create a functioning gdb. 
        if not arcpy.Exists(output_geodatabase):
            outFolder, outName = os.path.split(output_geodatabase) 
            arcpy.management.CreateFileGDB(outFolder, outName) #Create the gdb from the head and tail that was split above

        #In the next step, I am initializing a loop. The loop first starts with a count of zero,
        #In this loop, we will look through every featureclass that exists in the provided gdb.
        #We will describe it, and then look at its shape type. The shapeType from the user should be Point, Polyline, or Polygon.
        #If that is found in the featureclass, and it matches the shapeType input from the user, it will be brought into the new gdb.
        #Then you add a number and keep going

        featureclasses = arcpy.ListFeatureClasses()
        if not featureclasses:
            raise ValueError(f'There are no feature classes in {input_geodatabase}.')
            
        count = 0
        for f in featureclasses:
            desc = arcpy.Describe(f)
            if desc.shapeType == arcShape:
                arcpy.management.CopyFeatures(f, os.path.join(output_geodatabase, f))
                print(f'{f} was copied to {output_geodatabase}.')
                count += 1
       #if no feature classes are found to be of the shapeType prescribed by the user, then the loop is exited (count 0) and the user is notified.
        if count == 0:
            print(f'Your input has no {shapeType} feature classes.')

    except ValueError as e:
        print(f'Error {e}')
    except arcpy.ExecuteError: #Problem: an arcpy tool fails (ex. CreateFileGDB or CopyFeatures)
        print(f'ArcPy tool error: {arcpy.GetMessages(2)}')
    except Exception as e: #Problem: anything else unexpected
        print(f'Unexpected error: {e}')
            

###################################################################### 
# Problem 4 (40 Points)
#
# Given an input feature class or a shape file and a table in a geodatabase or a folder workspace,
# join the table to the feature class using one-to-one and export to a new feature class.
# Print the results of the joined output to show how many records matched and unmatched in the join operation. 

###################################################################### 

import arcpy
import os
def exportAttributeJoin(inputFc, idFieldInputFc, inputTable, idFieldTable, workspace):
    try:
        #Problem #1: no workspace
        if not arcpy.Exists(workspace):
            raise ValueError(f'{workspace} does not exist.')

        arcpy.env.workspace = workspace
        arcpy.env.overwriteOutput = True

        #Problem 2: the feature class input is not in the workspace. Or the table input is not in the workspace.
        if not arcpy.Exists(inputFc):
            raise ValueError(f'{inputFc} was not found.')
        if not arcpy.Exists(inputTable):
            raise ValueError(f'{inputTable} was not found.')
        
        #Problem 3: the join field does not exist in the feature class or in the table.
        feature_fields = [field.name for field in arcpy.ListFields(inputFc)]
        if idFieldInputFc not in feature_fields:
            raise ValueError(f'{idFieldInputFc} is not a field in {inputFc}.')
        table_fields = [field.name for field in arcpy.ListFields(inputTable)]
        if idFieldTable not in table_fields:
            raise ValueError(f'{idFieldTable} is not a field in {inputTable}.')

        #In this next step, we build the list of values that are in common between the two sources of data.
        #This is done by creating two lists, one for the feature class and from the table, and then comparing them
        #The count of shared values is shared with the user at the end.
        #THis does not yet mess with the outgoing export, so the user will still have complete information.
        
       #Move the join field values into a list, from the feature class
        feature_value = []
        with arcpy.da.SearchCursor(inputFc, [idFieldInputFc]) as cursor:
            for row in cursor:
                if row[0] is not None: #Skip null IDs, since a null cannot match anything in the join
                    feature_value.append(row[0])

        #Move the table field values to a list. 
        table_value = []
        with arcpy.da.SearchCursor(inputTable, [idFieldTable]) as cursor:
            for row in cursor:
                if row[0] is not None: #Skip null IDs here too
                    table_value.append(row[0])

        #Use the list of values to find common values
        common_values = 0
        feature_only = []
        for value in feature_value:
            if value in table_value:
                common_values += 1
            else:
                feature_only.append(value)

        #Now check values in the table that are not in the feature class
        table_only = []
        for value in table_value:
            if value not in feature_value:
                table_only.append(value)

        #All values that did not match
        uncommon_values = feature_only + table_only

        #This next step is for doing the join
        layer = arcpy.management.MakeFeatureLayer(inputFc, 'joinLayer') #Make the new layer to join to
        arcpy.management.AddJoin(layer, idFieldInputFc, inputTable, idFieldTable, join_type='KEEP_ALL')

        #The instructions say a user could input either a gdb or a folder
        #If it is a gdb, feature classes will be feature classes.
        #But if it is a folder, it will be a shapefile.
        #That means that you need to check if the workspace is a gdb or a folder.

        folder_type = os.path.splitext(os.path.basename(inputFc))[0]
        if workspace.lower().endswith('.gdb'):
            outputFc = os.path.join(workspace, f'{folder_type}_joined')
        else:
            outputFc = os.path.join(workspace, f'{folder_type}_joined.shp')

            #now, no matter what the user is copying into, the files will be the right format and not be an error
            
        arcpy.management.CopyFeatures(layer, outputFc)

        print(f'The join was successful and the output is in {outputFc}')
        print(f'Out of {len(feature_value)} records, {common_values} were matched between the data sources. {len(feature_only)} were unmatched.')
        if uncommon_values:
            if table_only:
                print('The following values were found only in the table:')
                print(table_only)
            if feature_only:
                print('The following values were found only in the feature class:')
                print(feature_only)

    except ValueError as e:
        print(f'Error {e}')
    except arcpy.ExecuteError: #Problem: an arcpy tool fails (ex. AddJoin or CopyFeatures)
        print(f'ArcPy tool error: {arcpy.GetMessages(2)}')
    except Exception as e: #Problem: anything else unexpected (ex. a cursor error)
        print(f'Unexpected error: {e}')


            
        
#####################################################################
# MAKE NO CHANGES BEYOND THIS POINT.
######################################################################
if __name__ == '__main__' and hawkid()[1] == "hawkid":
    print('### Error: YOU MUST provide your hawkid in the hawkid() function.')
