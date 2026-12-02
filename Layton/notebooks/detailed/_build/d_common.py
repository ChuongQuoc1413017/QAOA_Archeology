import nbformat as nbf


def new():
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.metadata["language_info"] = {"name": "python"}
    return nb


def md(nb, s):
    nb.cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))


def code(nb, s):
    nb.cells.append(nbf.v4.new_code_cell(s.strip("\n")))


SETUP = r'''
import os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display, Markdown, Image

LAYTON = os.path.abspath(os.path.join("..", ".."))      # this notebook lives in Layton/notebooks/detailed
PROJECT = os.path.abspath(os.path.join(LAYTON, ".."))
pd.set_option("display.width", 180, "display.max_columns", 30, "display.precision", 4, "display.max_colwidth", 90)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False})
'''
