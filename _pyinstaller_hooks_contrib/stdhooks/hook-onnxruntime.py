# ------------------------------------------------------------------
# Copyright (c) 2024 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

from PyInstaller.utils.hooks import collect_dynamic_libs

# Collect provider plugins from onnxruntime/capi.
binaries = collect_dynamic_libs("onnxruntime")

# Older versions of `onnxruntime` (for example, 1.19.2, the last available version for python 3.8 and 3.9) require this
# hidden import. On newer versions, numpy is collected automatically due to an import under `if typing.TYPE_CHECKING`
# block in `onnxruntime/capi/onnxruntime_inference_collection.py`.
hiddenimports = ['numpy']
