# -*- coding: utf-8 -*-
"""
Created on Sun Nov 22 18:21:22 2026

@author: hp
"""
import os
env = r"C:\Users\hp\anaconda3\envs\yf_env"
os.add_dll_directory(env + r"\Library\bin")
os.add_dll_directory(env + r"\DLLs")
os.environ["PATH"] = env + r"\Library\bin;" + os.environ["PATH"]

import sqlite3
print(sqlite3.sqlite_version)

import yfinance