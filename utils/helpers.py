# Purpose
# Reusable utilities
# Example: Read test data in JSON or excel file,generate random emails,logging


import json

def load_test_data(file_path):
    with open(file_path) as f:
        return json.load(f)