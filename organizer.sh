
#!/bin/bash

# Stop if a command fails
set -e

# Generate the current timestamp
timestamp=$(date +"%Y%m%d-%H%M%S")

# Define filenames
source_file="grades.csv"
archive_dir="archive"
archived_file="grades_${timestamp}.csv"
log_file="organizer.log"

echo "--- ALU Transcript Organizer ---"

# Check if grades.csv exists
if [ ! -f "$source_file" ]; then
    echo "Error: grades.csv was not found."
    exit 1
fi

# Create archive directory if it does not exist
mkdir -p "$archive_dir"

# Check that the archive filename does not already exist
if [ -e "$archive_dir/$archived_file" ]; then
    echo "Error: Archive filename already exists."
    exit 1
fi

# Move and rename the original grades.csv
mv "$source_file" "$archive_dir/$archived_file"

echo "Archived: $archived_file"

# Create a fresh empty grades.csv
touch "$source_file"

echo "Created a new empty grades.csv."

# Record the operation in organizer.log
printf "Timestamp: %s | Original filename: %s | Archived filename: %s\n" \
"$timestamp" "$source_file" "$archived_file" >> "$log_file"

echo "Archive details saved in organizer.log."

echo "--- Organizer completed successfully ---"
