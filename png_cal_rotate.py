import os
import math

def append_calibration_lines(file_path, degrees):
    # Calculate cosine and sine of the rotation angle in radians
    radians = math.radians(degrees)
    cos_theta = math.cos(radians)
    sin_theta = math.sin(radians)

    # Read existing lines from the png.cal file
    with open(file_path, 'r') as f:
        lines = f.readlines()

    # Initialize indices
    m00_index = None
    m11_index = None
    m10_index = None
    m01_index = None
    position_x_index = None
    position_y_index = None

    # Find the indices of M00, M11, M10, M01, POSITION_X, and POSITION_Y
    for i, line in enumerate(lines):
        if line.startswith("M00="):
            m00_index = i
        elif line.startswith("M11="):
            m11_index = i
        elif line.startswith("M10="):
            m10_index = i
        elif line.startswith("M01="):
            m01_index = i
        elif line.startswith("POSITION_X="):
            position_x_index = i
        elif line.startswith("POSITION_Y="):
            position_y_index = i

    # If any of the required indices are not found, raise an error
    if None in [m00_index, m11_index, m10_index, m01_index, position_x_index, position_y_index]:
        raise ValueError("One or more required lines are missing from the .cal file.")

    # Extract existing transformation values
    existing_M00 = float(lines[m00_index].split('=')[1].strip())
    existing_M11 = float(lines[m11_index].split('=')[1].strip())
    existing_M10 = float(lines[m10_index].split('=')[1].strip())
    existing_M01 = float(lines[m01_index].split('=')[1].strip())

    # Extract existing position values
    position_x = float(lines[position_x_index].split('=')[1].strip())
    position_y = float(lines[position_y_index].split('=')[1].strip())

    # Compute new transformation values
    new_M00 = cos_theta * existing_M00 - sin_theta * existing_M01
    new_M11 = cos_theta * existing_M11 + sin_theta * existing_M10
    new_M10 = cos_theta * existing_M10 - sin_theta * existing_M11
    new_M01 = sin_theta * existing_M00 + cos_theta * existing_M01

    # Update the lines with the new values
    lines[m00_index] = f"M00={new_M00}\n"
    lines[m11_index] = f"M11={new_M11}\n"
    lines[m10_index] = f"M10={new_M10}\n"
    lines[m01_index] = f"M01={new_M01}\n"
    lines[position_x_index] = f"POSITION_X={position_x}\n"
    lines[position_y_index] = f"POSITION_Y={position_y}\n"

    # Write the modified lines back to the png.cal file
    with open(file_path, 'w') as f:
        f.writelines(lines)

def get_rotation_degrees():
    direction = input("Rotate clockwise or counter-clockwise? (cw/ccw): ").strip().lower()
    while direction not in ("cw", "ccw"):
        direction = input("Please enter 'cw' for clockwise or 'ccw' for counter-clockwise: ").strip().lower()
    degrees = float(input("Enter the degrees of rotation: "))
    return degrees if direction == "cw" else -degrees

def rotate_single():
    s_fn_input = input("Enter the file name without the .png.cal extension: ")
    s_fn = f"{s_fn_input}.png.cal"
    s_fn_degrees = get_rotation_degrees()
    append_calibration_lines(s_fn, s_fn_degrees)

def rotate_multiple():
    print("Please choose from the menu based on the shared portion of the filename. DO NOT INCLUDE THE .png.cal IN ANY PORTION OF THESE FILENAME OPTIONS.")
    print(" ")
    print("Menu:")
    print("0 - Begins With")
    print("1 - Ends With")
    print("2 - Begins With & Ends With")
    choice_mult = input("Enter filename search preference from menu:")

    if choice_mult == "0":
        mult_fn_bw()
    elif choice_mult == "1":
        mult_fn_ew()
    elif choice_mult == "2":
        mult_fn_bw_ew()

def mult_fn_bw():
    mult_fn_bw_input = input("Enter the common 'begins with' portion of the file name without the .png.cal extension: ")
    mult_bw_fn = []
    for file in os.listdir():
        if file.startswith(mult_fn_bw_input) and file.endswith(".png.cal"):
            mult_bw_fn.append(file)
    mult_fn_bw_degrees = get_rotation_degrees()
    for file in mult_bw_fn:
        append_calibration_lines(file, mult_fn_bw_degrees)

def mult_fn_ew():
    mult_fn_ew_input = input("Enter the common 'ends with' portion of the file name without the .png.cal extension: ")
    mult_ew_fn = []
    for file in os.listdir():
        if file.endswith(f"{mult_fn_ew_input}.png.cal"):
            mult_ew_fn.append(file)
    mult_fn_ew_degrees = get_rotation_degrees()
    for file in mult_ew_fn:
        append_calibration_lines(file, mult_fn_ew_degrees)

def mult_fn_bw_ew():
    mult_fn_2_bw_input = input("Enter the common 'begins with' portion of the file name without the .png.cal extension: ")
    mult_fn_2_ew_input = input("Enter the common 'ends with' portion of the file name without the .png.cal extension: ")
    mult_2_fn = []
    for file in os.listdir():
        if file.startswith(mult_fn_2_bw_input) and file.endswith(f"{mult_fn_2_ew_input}.png.cal"):
            mult_2_fn.append(file)
    mult_fn_2_degrees = get_rotation_degrees()
    for file in mult_2_fn:
        append_calibration_lines(file, mult_fn_2_degrees)

def rotate_all():
    all_fn = []
    for file in os.listdir():
        if file.endswith(".png.cal"):
            all_fn.append(file)
    all_fn_degrees = get_rotation_degrees()
    for file in all_fn:
        append_calibration_lines(file, all_fn_degrees)

def main():
    print("For this script to work the python script must be placed in the folder with the png.cal file(s) you intend to calibrate.")
    print(" ")
    print("A png.cal file MUST be made for the png you're rotating using JOSM.")
    print(" ")
    print("There are 3 calibration options (single, multiple, all, & revert) and a Quit option.")
    print("Single uses an exact name, multiple uses shared portions of file names, and all rotates every image.")
    print("After you finish, the menu will reappear. You can use the menu to run the script again or Quit to exit the script.")
    print(" ")
    print("Please select your calibration preferences in the menu below using its assigned number.")
    print(" ")
    while True:
        print("Menu:")
        print("0 - Rotate Single PNG")
        print("1 - Rotate Multiple PNGs")
        print("2 - Rotate All PNGs")
        print("3 - Quit")
        print(" ")
        choice = input("Enter calibration preference from menu:")

        if choice == "0":
            rotate_single()
        elif choice == "1":
            rotate_multiple()
        elif choice == "2":
            rotate_all()
        elif choice == "3":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
