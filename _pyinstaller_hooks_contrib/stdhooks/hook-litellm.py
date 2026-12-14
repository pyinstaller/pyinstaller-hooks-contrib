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

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# The `litellm.rust_bridge._native` extension imports Python modules from `litellm.rust_bridge` (for example,
# `litellm.rust_bridge.host`) from native code, so they are not visible to the modulegraph.
hiddenimports = collect_submodules('litellm.rust_bridge')

# litellm reads JSON data files (model cost map, tokenizer files, ...) from the package directory at import time.
datas = collect_data_files('litellm')
