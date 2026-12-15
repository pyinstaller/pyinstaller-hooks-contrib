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

from PyInstaller.utils.hooks import collect_data_files

# pyfiglet loads its fonts from the `pyfiglet.fonts` package via `importlib.resources`, using the package name as a
# string. Nothing imports `pyfiglet.fonts` directly, so it has to be added as a hidden import (otherwise it ends up as
# a namespace package, which `importlib.resources` cannot handle under python 3.9); the font files are data files.
hiddenimports = ['pyfiglet.fonts']
datas = collect_data_files('pyfiglet')
