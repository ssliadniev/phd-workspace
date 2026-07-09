================================================================================
Experimental Tensile Stress-Strain Dataset for 3D-Printed PLA:
Mechanical Response of a Representative Volume Element
================================================================================

DESCRIPTION
--------------------------------------------------------------------------------
Datasets containing information on the microstructure of composite, polycrystalline,
and mesoporous materials, as well as information on the stress, boundary, and
thermal state of a representative volume element for various types of loading.
This specific dataset contains raw and processed tensile testing data for
3D-printed PLA specimens.

FILE STRUCTURE
--------------------------------------------------------------------------------
* Tensile_Dataset.csv: The master dataset containing the time-series
  testing data for all 15 specimens, combined with their respective geometric
  metadata (thickness and width).

DATA DICTIONARY (Columns in Tensile_Dataset_Combined.csv)
--------------------------------------------------------------------------------
Specimen_ID           : Unique identifier for the tested sample (e.g., Tensile1)
Specimen_thickness_mm : Extracted specimen thickness [millimeters (mm)]
Specimen_width_mm     : Extracted specimen width [millimeters (mm)]
Test_time_s           : Test time [seconds (s)]
Standard_travel_mm    : Machine crosshead travel [millimeters (mm)]
Strain                : Relative deformation [mm/mm (or %)]
Standard_force_N      : Measured force [Newtons (N)]


METHODOLOGY
--------------------------------------------------------------------------------
* Material: 3D-Printed PLA (Polylactic Acid)
* Testing Standard: [standard used]
* Testing Machine: [machine name/model]
* Test Speed: 1 mm/min (as noted in specimen metadata)
* Environmental Conditions: [conditions]
* Quality Control: Specimens were visually inspected for 3D printing defects prior
  to testing. The testing equipment was properly calibrated before the experiment.
* Data Processing: Specimen geometry (thickness and width) was extracted from
  the raw .TRA file headers and concatenated with the raw test data using a
  custom Python script to create a unified tidy dataset.


CONTACT / AUTHORS
--------------------------------------------------------------------------------
* [Authors]
* [University]
