import subprocess
import os

qgis_executable = r"C:\Program Files\QGIS 3.40.10\bin\qgis-ltr-bin.exe" 
project_file = r"Z:\METEC Configuration\Locations\EmissionPointLocations.qgz"

if not os.path.exists(qgis_executable):
    print(f"Error: QGIS executable not found at '{qgis_executable}'")
elif not os.path.exists(project_file):
    print(f"Error: QGIS project file not found at '{project_file}'")
else:
    try:
        subprocess.Popen([qgis_executable, project_file])
        print("QGIS launched successfully with project.")
    except Exception as e:
        print(f"Error launching QGIS: {e}")
