def get_filename():
    """Get valid filename from user with input validation."""
    while True:
        filename = input("Enter the filename to read (e.g., input.txt): ").strip()
        if filename:
            return filename
        print(" Error: Filename cannot be empty.")

def read_file(filename):
    """Read file content with error handling."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"The file '{filename}' was not found.")
    except PermissionError:
        raise PermissionError(f"Permission denied to read '{filename}'.")
    except UnicodeDecodeError:
        raise UnicodeDecodeError(f"Could not decode '{filename}'. It might be binary.")
    except IsADirectoryError:
        raise IsADirectoryError(f"'{filename}' is a directory, not a file.")

def modify_content(content):
    """Convert text to uppercase and add line numbers."""
    if not content.strip():
        print("⚠️  Warning: File is empty or contains only whitespace.")
        return "MODIFIED: " + content
    
    lines = [f"{i:3d}. {line.upper()}" for i, line in enumerate(content.split('\n'), 1)]
    return '\n'.join(lines)

def write_file(filename, content):
    """Write content to file with error handling."""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
    except PermissionError:
        raise PermissionError(f"Cannot write to '{filename}'.")

def main():
    """Main program function."""
    print("=" * 50)
    print("        FILE MODIFICATION PROGRAM")
    print("=" * 50)
    print("1. Read a file\n2. Modify content\n3. Save to new file")
    print("=" * 50)
    
    try:
        # Get filename
        filename = get_filename()
        
        # Read file
        print(f" Reading: {filename}")
        content = read_file(filename)
        print(" File read successfully!")
        
        # Modify content
        modified_content = modify_content(content)
        
        # Create output filename
        output_filename = f"{filename.rsplit('.', 1)[0]}_modified.{filename.rsplit('.', 1)[1]}" if '.' in filename else f"{filename}_modified"
        
        # Write output file
        write_file(output_filename, modified_content)
        print(f" Saved as: {output_filename}")
        print(f" Success! Modified content written.")
        
    except (FileNotFoundError, PermissionError, UnicodeDecodeError, IsADirectoryError) as e:
        print(f" Error: {e}")
    except KeyboardInterrupt:
        print("\n Program interrupted. Goodbye!")
    except Exception as e:
        print(f" Unexpected error: {e}")
    
    print("\nThank you for using the program!")

if __name__ == "__main__":
    main()
