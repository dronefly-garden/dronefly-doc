# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# The autodoc modules come from the bot's editable install that `uv sync` sets
# up (../dronefly, see .readthedocs.yml and .github/workflows/docs.yml); no
# sys.path setup is needed here.


# -- Project information -----------------------------------------------------

project = "Dronefly Project"
copyright = "2020-2026, Dronefly Project team"
author = "Dronefly Project team"
programming_language = "py"


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
    "sphinx.ext.doctest",
    "sphinx.ext.imgconverter",
]

autosectionlabel_prefix_document = True

intersphinx_mapping = {
    "redbot": ("https://docs.discord.red/en/stable", None),
    "pyinaturalist": ("https://pyinaturalist.readthedocs.io/en/main", None),
    "pyinaturalist_convert": (
        "https://pyinaturalist-convert.readthedocs.io/en/main",
        None,
    ),
}

# Add any paths that contain templates here, relative to this directory.
templates_path = ["_templates"]

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_logo = "Pictures/eristalis_1.png"
html_theme = "furo"

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ["_static"]

master_doc = "index"
