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

# `xnat.convert_xsd` reads the source of `xnat/header.py` at import time (it is used as a template for the generated
# classes), so the file needs to be collected as a data file, in addition to being collected as a module.
datas = collect_data_files('xnat', include_py_files=True, includes=['header.py'])
