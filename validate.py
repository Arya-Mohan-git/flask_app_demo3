import yaml
with open(".github/workflows/python_app.yml", "r") as file:    
    data = yaml.safe_load(file)
    print(data)