# ------------------------------------------------------------------
# Copyright (c) 2020-2021 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

from PyInstaller.utils.hooks import is_module_satisfies

hiddenimports = ["decimal"]

# In contemporary versions of pymssql, the _mssql extension is placed inside pymssql package.
if is_module_satisfies("pymssql > 2.1.5"):
    hiddenimports += ["pymssql._mssql", "uuid"]
else:
    hiddenimports += ["_mssql"]

# pymssql 2.6.0 added an import of ipaddress to pymssql._mssql extension; a corresponding hidden import is required on
# some (earlier) versions of python (e.g., 3.10 on Windows).
if is_module_satisfies("pymssql >= 2.6.0"):
    hiddenimports += ["ipaddress"]
