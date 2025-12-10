"""File operations."""


def read_file_contents(filepath: str) -> str:
    """Read file contents and return as string."""
    with open(filepath, 'r', encoding='ascii') as f:
        return f.read()


def read_file_contents_to_list(filepath: str) -> list:
    """Read file contents line by line, return as list without newlines."""
    with open(filepath, 'r', encoding='ascii') as f:
        lines = f.readlines()
        return [line.rstrip('\n') for line in lines]


def read_csv_file(filepath: str, delimiter: str = ',') -> list:
    """Read CSV file and return list of lists."""
    lines = read_file_contents_to_list(filepath)
    result = []
    for line in lines:
        values = line.split(delimiter)
        result.append(values)
    return result


def write_contents_to_file(filepath: str, contents: str) -> None:
    """Write string contents to file."""
    with open(filepath, 'w', encoding='ascii') as f:
        f.write(contents)


def write_lines_to_file(filepath: str, lines: list) -> None:
    """Write list of strings to file, each on separate line. No newline after last line."""
    with open(filepath, 'w', encoding='ascii') as f:
        for i, line in enumerate(lines):
            if i == len(lines) - 1:
                # Last line - no newline
                f.write(line)
            else:
                f.write(line + '\n')


def write_csv_file(filepath: str, data: list, delimiter: str = ',') -> None:
    """Write list of lists to CSV file."""
    lines = []
    for row in data:
        line = delimiter.join(row)
        lines.append(line)
    write_lines_to_file(filepath, lines)


def merge_dates_and_towns_into_csv(dates_filepath: str, towns_filepath: str, output_filepath: str) -> None:
    """Merge dates and towns files into one CSV file."""
    # Read dates file (colon-separated)
    dates_lines = read_file_contents_to_list(dates_filepath)
    dates = []
    names_list = []
    
    for line in dates_lines:
        parts = line.split(':')
        if len(parts) == 2:
            name = parts[0]
            date = parts[1]
            dates.append([name, date])
            names_list.append(name)
    
    # Read towns file (colon-separated)
    towns_lines = read_file_contents_to_list(towns_filepath)
    towns_dict = {}
    
    for line in towns_lines:
        parts = line.split(':')
        if len(parts) == 2:
            name = parts[0]
            town = parts[1]
            towns_dict[name] = town
            if name not in names_list:
                names_list.append(name)
    
    # Create dates dictionary
    dates_dict = {}
    for name, date in dates:
        dates_dict[name] = date
    
    # Create result list
    result = [["name", "town", "date"]]
    
    # Process names in order: first from dates file, then from towns file
    # First add all names from dates
    for name, date in dates:
        row = [name]
        if name in towns_dict:
            row.append(towns_dict[name])
        else:
            row.append("-")
        row.append(date)
        result.append(row)
    
    # Then add names from towns that weren't in dates
    for name, town in towns_dict.items():
        if name not in dates_dict:
            row = [name, town, "-"]
            result.append(row)
    
    # Write to CSV file
    write_csv_file(output_filepath, result)
