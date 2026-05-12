def getSampleRate(lines):
    sample_rate = int(lines[0].split(" ")[3])
    return sample_rate

def getChannels(lines):
    channels_lines = lines[5:28]
    channels = []
    for line in channels_lines:
        channels.append(line.split(" ")[2][:-1])
    return channels

def getFilesWithSeazures(file):
    files_with_seizures = []

    with open(file, "r") as file:
        current_file_info = {}
        for line in file:
            parts = [part.strip() for part in line.split(":")]
            if len(parts) >= 2:
                if parts[0] == "Number of Seizures in File" and int(parts[1]) == 1:
                    files_with_seizures.append(current_file_info)
                elif parts[0] == "File Name":
                    current_file_info = {"File Name": parts[1]}
                elif parts[0] in ["Seizure Start Time", "Seizure End Time"]:
                    current_file_info[parts[0]] = int(parts[1].split()[0])
    return files_with_seizures

def getEDFSummary(file_directory):
    with open(file_directory, "r") as my_file:
        lines = my_file.readlines()
        
        sample_rate = getSampleRate(lines)
        channels = getChannels(lines)
        files_with_seizures = getFilesWithSeazures(file_directory)

    return sample_rate, channels, files_with_seizures

