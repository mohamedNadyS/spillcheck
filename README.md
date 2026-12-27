# spillcheck
**pass your logs by it before asking an AI to solve the error so you don't need to change your credentials**

## Installation
to install _**spillcheck**_ there is 2 methods to do it
### Method 1
run `curl -LsSf https://raw.githubusercontent.com/mohamedNadyS/spillcheck/refs/heads/main/install.sh | bash` in your terminal
### Method 2
2. Install `install.sh` file then run it as excutable

_note: the project works only for linux and mac_
## Commands
### scan
scan your log file and find patterns' type and count

```bash
spillcheck scan logs/data.log -s
```
- To save the scan results as json file use `--save` or `-s`, will be saved in the same input file path with the name [OGNAME].scan.json
- To force overwrite scan results file if it's already exists under the same path use `--force` or `-f`, note: it's useless unless you trigger the save flag

### clean
clean your log file and save sanitized version with the same path with _sanitized in the name

```bash
spill check clean logs/data.log
```
- To clean the file without returning scan results in the terminal use `--no-scan` or `-s`
- To change the output file name use `--output-name` or `-n` followed by the new name
- To change the output file extension use `--output-ext` or `-e` followed by the new extension leaded by dot or not
- To force overwrite the output file if it's already exists under the same path use `--force` or `-f`
---
### Disclammer
the tool doesn't include all possible credentials patterns yet so double check the result before sharing it