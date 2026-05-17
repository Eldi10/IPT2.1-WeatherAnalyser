import pytest
from weather_analyser import csv_einlesen, merge_sort, minimum, maximum, durchschnitt

@pytest.fixture
def test_daten():
    return [
        {'datum': '2024-01-01', 'temperatur': 10.0, 'windgeschwindigkeit': 20, 'schneehoehe': 50},
        {'datum': '2024-01-02', 'temperatur': -5.0, 'windgeschwindigkeit': 10, 'schneehoehe': 60},
        {'datum': '2024-01-03', 'temperatur': 20.0, 'windgeschwindigkeit': 30, 'schneehoehe': 40}
    ]

def test_csv_nicht_vorhanden():
    with pytest.raises(FileNotFoundError):
        csv_einlesen("datei_existiert_nicht.csv")

def test_merge_sort_funktion(test_daten):
    sortiert = merge_sort(test_daten, 'temperatur')
    assert sortiert[0]['temperatur'] == -5.0
    assert sortiert[-1]['temperatur'] == 20.0

def test_minimum_funktion(test_daten):
    res = minimum(test_daten, 'temperatur')
    assert res['temperatur'] == -5.0

def test_maximum_funktion(test_daten):
    res = maximum(test_daten, 'temperatur')
    assert res['temperatur'] == 20.0

def test_durchschnitt_funktion(test_daten):
    res = durchschnitt(test_daten, 'temperatur')
    assert res == 8.33  

def test_statistik_leer():
    assert minimum([], 'temperatur') is None
    assert maximum([], 'temperatur') is None
    assert durchschnitt([], 'temperatur') is None