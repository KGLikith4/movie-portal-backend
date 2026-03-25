# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 14:49:37 2026

@author: My Pc
"""

import requests

API_KEY = "519dd282"

def get_movie(movie_name):
    
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
    
    response = requests.get(url)
    
    data = response.json()
    
    return data