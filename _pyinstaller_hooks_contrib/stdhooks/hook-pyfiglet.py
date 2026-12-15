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

# pyfiglet loads its fonts from `pyfiglet/fonts` via `importlib.resources`. The directory has no `__init__.py`,
# so it is not picked up as a package; without the font files, `pyfiglet.figlet_format()` fails with
# `ModuleNotFoundError: No module named 'pyfiglet.fonts'`.
datas = collect_data_files('pyfiglet')
