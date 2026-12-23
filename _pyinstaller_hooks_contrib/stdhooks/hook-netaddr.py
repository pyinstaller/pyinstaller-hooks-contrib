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

# The OUI/IAB registry files (`netaddr/eui/*.idx`, `netaddr/eui/*.txt`) and the IANA address space files
# (`netaddr/ip/*.xml`) are read when `EUI.oui`, `EUI.iab`, `EUI.info` or `IPAddress.info` is accessed.
datas = collect_data_files('netaddr')
