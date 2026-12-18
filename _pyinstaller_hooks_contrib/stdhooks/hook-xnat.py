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

# `xnat.convert_xsd` reads the source of `xnat/header.py` at import time (it is used as a template for the generated
# classes), so the module needs to be collected in source form. There is no explicit import of `xnat.header`, so it
# also needs to be added to hidden imports.
hiddenimports = ['xnat.header']
module_collection_mode = {
    'xnat.header': 'py',
}
