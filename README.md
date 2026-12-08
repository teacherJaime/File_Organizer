# Automated File Organizer

Now you can automatically declutter a specific directory (such as `Downloads`) by sorting files into categorized folders based on their file extensions.

## Purpose
Over time, a `Downloads` folder quickly turns into a mix of PDFs, installers, images, and compressed archives. I built this project to solve that daily struggle with a fast, zero-dependency Python automation tool that keeps directories structured without manual sorting.

## How It Works
Just Python's built-in standard libraries, no third-party packages required:
* **`pathlib`**: Handles filesystem paths cleanly across macOS, Windows, and Linux, extracts file extensions (`.suffix`), and creates destination directories dynamically.
* **`shutil`**: Safely moves files from the root directory into their respective category folders.
* **`os`**: Prevents the script from accidentally moving itself if stored inside the target directory.

### Key Features
* It sorts files into `Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Installers`, and `Others`.
* If a file with the same name already exists in the destination folder, it automatically adds an incremental counter (e.g., `report_1.pdf`) instead of overwriting existing data.
* It ignores existing directories and hidden OS files (such as `.DS_Store`).

## What you need

* Python 3.6 or higher

You are welcome to clone this repository, customize the extension categories, and adapt it to your own workflow:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/automated-file-organizer.git](https://github.com/YOUR-USERNAME/automated-file-organizer.git)
   cd automated-file-organizer

Feel free to fork this repo, open an issue, or submit a pull request with improvements!