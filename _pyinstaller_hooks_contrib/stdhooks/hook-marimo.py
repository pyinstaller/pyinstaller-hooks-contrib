# ------------------------------------------------------------------
# Copyright (c) 2026 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata

# The web frontend (`marimo/_static`) and other package data files are needed when serving notebooks (e.g., via
# `marimo.create_asgi_app()`); without them, the server fails to find its static files and returns HTTP 500.
# The `_lsp` directory contains a bundled Node.js-based language server (~80 MB) that is used only by the notebook
# editor and requires an external Node.js runtime, so we do not collect it.
datas = collect_data_files('marimo', excludes=['_lsp/**'])

# `marimo._version` queries the distribution metadata. Depending on the installation, the distribution is either
# `marimo` or `marimo-base` (the slim distribution).
for _dist_name in ('marimo', 'marimo-base'):
    try:
        datas += copy_metadata(_dist_name)
    except Exception:
        pass

# `marimo._output.md` passes `pymdownx` extensions to `markdown` by their names (strings), so they are imported
# dynamically and are not visible to PyInstaller's modulegraph.
hiddenimports = collect_submodules('pymdownx')
