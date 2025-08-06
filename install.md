# fastapiCustomers guide installation

## Create environment

### **anaconda**
Activate your conda virtual environment and run the `.yaml` file as follows:
```bash
conda env create -f environment.yml
activate fastapicustomers
```

### **pip**
To create a virtual environment using python run:
```bash
python -m venv
```
**Note**. I´ts important to have a python version >=3.9

Activate the virtual environment
```bash
source venv/bin/activate
```
Install the file `requirements.txt`
```bash
pip install -r requirements
```