# fastapiCustomers

By: J. E. Salgado-Hernández

This is an API to register customers, transactions and invoives.


## Requirements


```bash
- fastapi['standard']==0.115.3
- sqlmodel==0.0.22
- pytest==8.4.1
```



In order to run fastapi in **developer mode**, just activate the virtual environment and run the following command:
```bash
fastapi dev
```

## Project Organization

    ├── LICENSE
    ├── .gitignore
    ├── environment.yml     
    ├── requirements.txt
    ├── README.md
    ├── install.md
    ├── app
    │   ├── __init__.py
    │   ├── main.py      
    │   ├── dependencies.py        
    │   ├── tests    
    │   │   ├── __init__.py
    │   │   ├── tests_customers.py      
    │   │   └── tests.py  
    │   └── routers
    │       ├── __init__.py
    │       ├── customers.py      
    │       ├── invoices.py
    │       ├── plans.py transactions.py
    │       └── transactions.py
    ├── tests
    ├── db.py
    ├── confitest.py
    └── models.py


## License

No license file
