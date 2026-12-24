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

import pathlib
import sys

import pytest
from PyInstaller import isolated
from PyInstaller.compat import is_darwin, is_linux, is_py39, is_win
from PyInstaller.utils.hooks import (
    can_import_module,
    get_module_attribute,
    is_module_satisfies,
)
from PyInstaller.utils.tests import importorskip, importable, requires, xfail


@importorskip('webrtcvad')
def test_webrtcvad(pyi_builder):
    pyi_builder.test_source(
        '''
        import webrtcvad
        assert webrtcvad.__version__ != "unknown"
        assert not webrtcvad.Vad(1).is_speech(bytes(640), 16000)
        '''
    )


@importorskip('pyogrio')
def test_pyogrio(pyi_builder):
    pyi_builder.test_source(
        """
        import pyogrio
        info = pyogrio.read_info(b'{"type":"FeatureCollection","features":[]}')
        assert info['driver'] == 'GeoJSON'
        """
    )


@importorskip('fiona')
def test_fiona(pyi_builder):
    pyi_builder.test_source(
        '''
        import fiona
        '''
    )


@importorskip('fiona')
def test_fiona_transform(pyi_builder):
    # Test that fiona in frozen application has access to its projections database. If projection data is unavailable,
    # the transform becomes an identity transform.
    pyi_builder.test_source(
        """
        from fiona.transform import transform_geom
        from fiona.crs import from_epsg

        eiffel_tower = {
            'type': 'Point',
            'coordinates': (2.294694, 48.858093),
        }

        crs_source = from_epsg(4326)  # WGS84
        crs_target = from_epsg(25831)  # ETRS89 / UTM zone 31N

        transformed = transform_geom(crs_source, crs_target, eiffel_tower)
        print(f"Transformed point: {transformed}")

        # Expected coordinates: obtained by manually running this program unfrozen
        EXPECTED_COORDINATES = (448265.9146792292, 5411920.651338793)
        EPS = 1e-6

        delta = [abs(value - expected) for value, expected in zip(transformed["coordinates"], EXPECTED_COORDINATES)]
        print(f"Delta: {delta}")
        assert all([value < EPS for value in delta]), f"Delta {delta} exceeds threshold!"
        """
    )


@importorskip('jinxed')
def test_jinxed(pyi_builder):
    pyi_builder.test_source(
        '''
        import jinxed
        jinxed.setupterm('xterm')
        assert jinxed._terminal.TERM.terminfo is jinxed.terminfo.xterm
        '''
    )


@importorskip("geopandas")
def test_geopandas(pyi_builder):
    pyi_builder.test_source(
        '''
        import geopandas
        '''
    )


@importorskip('trimesh')
def test_trimesh(pyi_builder):
    pyi_builder.test_source(
        """
        import trimesh
        """
    )


@importorskip('apscheduler')
def test_apscheduler(pyi_builder):
    pyi_builder.test_source(
        """
        import asyncio
        import datetime
        import random
        import time

        from apscheduler.schedulers.asyncio import AsyncIOScheduler


        def tick():
            now = datetime.datetime.now(tz=datetime.timezone.utc)
            value = random.randint(0, 100)
            print(f"Tick! Current time is: {now}, random value: {value}")


        async def main():
            # Specify the timezone to use, to make the test invariant to TZ environment variable (which might be set
            # to UCT0 or GMT+12, which is valid but not supported by `tzlocal` that is used by `apscheduler` behind the
            # scenes.
            scheduler = AsyncIOScheduler(timezone=datetime.timezone.utc)
            scheduler.add_job(tick, "interval", seconds=1)
            scheduler.start()

            # Run for five seconds
            start_time = time.time()
            while time.time() - start_time < 5.0:
                await asyncio.sleep(0.1)


        asyncio.run(main())
        """)


@importorskip('boto')
@xfail(reason='boto does not fully support Python 3')
def test_boto(pyi_builder):
    pyi_builder.test_script('pyi_lib_boto.py')


@xfail(reason='Issue #1844.')
@importorskip('boto3')
def test_boto3(pyi_builder):
    pyi_builder.test_source(
        """
        import boto3
        session = boto3.Session(region_name='us-west-2')

        # verify all clients
        for service in session.get_available_services():
            session.client(service)

        # verify all resources
        for resource in session.get_available_resources():
            session.resource(resource)
        """)


@xfail(reason='Issue #1844.')
@importorskip('botocore')
def test_botocore(pyi_builder):
    pyi_builder.test_source(
        """
        import botocore
        from botocore.session import Session
        session = Session()
        # verify all services
        for service in session.get_available_services():
            session.create_client(service, region_name='us-west-2')
        """)


@xfail(is_darwin, reason='Issue #1895.')
@importorskip('enchant')
def test_enchant(pyi_builder):
    pyi_builder.test_script('pyi_lib_enchant.py')


@importorskip('zmq')
def test_zmq(pyi_builder):
    pyi_builder.test_source(
        """
        import zmq
        print(zmq.__version__)
        print(zmq.zmq_version())
        # This is a problematic module and might cause some issues.
        import zmq.utils.strtypes
        """)


@importorskip('pylint')
def test_pylint(pyi_builder):
    pyi_builder.test_source(
        """
        # The following more obvious test doesn't work::
        #
        #   import pylint
        #   pylint.run_pylint()
        #
        # because pylint will exit with 32, since a valid command
        # line wasn't given. Instead, provide a valid command line below.

        from pylint.lint import Run
        Run(['-h'])
        """)


@importorskip('markdown')
def test_markdown(pyi_builder):
    # Markdown uses __import__ed extensions. Make sure these work by
    # trying to use the 'toc' extension, using both short and long format.
    pyi_builder.test_source(
        """
        import markdown
        print(markdown.markdown('testing',
            extensions=['toc']))
        print(markdown.markdown('testing',
            extensions=['markdown.extensions.toc']))
        """)


@importorskip('pylsl')
def test_pylsl(pyi_builder):
    pyi_builder.test_source(
        """
        import pathlib
        import pylsl

        print(f"version: {pylsl.__version__}")
        print(f"library version: {pylsl.library_version()}")
        print(f"library info: {pylsl.library_info()}")

        # Ensure that bundled shared library is used
        try:
            from pylsl.lib import lib as cdll  # pylsl >= 0.17.0
        except ImportError:
            from pylsl.pylsl import lib as cdll  # older versions

        print(f"cdll: {cdll}")
        pkg_path = pathlib.Path(pylsl.__file__).parent.resolve()
        cdll_path = pathlib.Path(cdll._name).resolve()
        print(f"pkg_path: {pkg_path}")
        print(f"cdll_path: {cdll_path}")
        assert pkg_path in cdll_path.parents, "Loaded shared library is not the bundled one!"
        """)


@importorskip('lxml')
def test_lxml_isoschematron(pyi_builder):
    pyi_builder.test_source(
        """
        # The import of this module triggers the loading of some
        # required XML files.
        from lxml import isoschematron
        """)


@importorskip('openpyxl')
def test_openpyxl(pyi_builder):
    pyi_builder.test_source(
        """
        # Test the hook to openpyxl
        from openpyxl import __version__
        """)


@importorskip('pyodbc')
def test_pyodbc(pyi_builder):
    pyi_builder.test_source(
        """
        # pyodbc is a binary Python module. On Windows when installed with easy_install
        # it is installed as zipped Python egg. This binary module is extracted
        # to PYTHON_EGG_CACHE directory. PyInstaller should find the binary there and
        # include it with frozen executable.
        import pyodbc
        """)


@importorskip('pyttsx')
def test_pyttsx(pyi_builder):
    pyi_builder.test_source(
        """
        # Basic code example from pyttsx tutorial.
        # http://packages.python.org/pyttsx/engine.html#examples
        import pyttsx
        engine = pyttsx.init()
        engine.say('Sally sells seashells by the seashore.')
        engine.say('The quick brown fox jumped over the lazy dog.')
        engine.runAndWait()
        """)


@importorskip('pyttsx3')
def test_pyttsx3(pyi_builder):
    pyi_builder.test_source("""
        import pyttsx3
        engine = pyttsx3.init()
    """)


@importorskip('pycparser')
def test_pycparser(pyi_builder):
    pyi_builder.test_script('pyi_lib_pycparser.py')


@importorskip('Crypto')
def test_pycrypto(pyi_builder):
    pyi_builder.test_source(
        """
        import binascii
        from Crypto.Cipher import AES
        BLOCK_SIZE = 16
        print('AES null encryption, block size', BLOCK_SIZE)
        # Just for testing functionality after all
        print('HEX', binascii.hexlify(
            AES.new(b"\\0" * BLOCK_SIZE, AES.MODE_ECB).encrypt(b"\\0" * BLOCK_SIZE)))
        from Crypto.PublicKey import ECC
        """)


@importorskip('Cryptodome')
def test_cryptodome(pyi_builder):
    pyi_builder.test_source(
        """
        from Cryptodome import Cipher
        from Cryptodome.PublicKey import ECC
        print('Cryptodome Cipher Module:', Cipher)
        """)


@importorskip('h5py')
def test_h5py(pyi_builder):
    pyi_builder.test_source("""
        import h5py
        """)


@importorskip('unidecode')
def test_unidecode(pyi_builder):
    pyi_builder.test_source("""
        from unidecode import unidecode

        # Unidecode should not skip non-ASCII chars if mappings for them exist.
        assert unidecode(u"kožušček") == "kozuscek"
        """)


@importorskip('pinyin')
def test_pinyin(pyi_builder):
    pyi_builder.test_source("""
        import pinyin
        """)


@importorskip('uvloop')
@pytest.mark.darwin
@pytest.mark.linux
def test_uvloop(pyi_builder):
    pyi_builder.test_source("import uvloop")


@importorskip('web3')
def test_web3(pyi_builder):
    pyi_builder.test_source("import web3")


@importorskip('phonenumbers')
def test_phonenumbers(pyi_builder):
    pyi_builder.test_source("""
        import phonenumbers

        number = '+17034820623'
        parsed_number = phonenumbers.parse(number)

        assert(parsed_number.country_code == 1)
        assert(parsed_number.national_number == 7034820623)
        """)


@importorskip('pendulum')
def test_pendulum(pyi_builder):
    pyi_builder.test_source("""
        import pendulum

        print(pendulum.now().isoformat())
        """)


@importorskip('humanize')
def test_humanize(pyi_builder):
    pyi_builder.test_source("""
        import humanize
        from datetime import timedelta

        print(humanize.naturaldelta(timedelta(seconds=125)))
        """)


@importorskip('argon2')
def test_argon2(pyi_builder):
    pyi_builder.test_source("""
        from argon2 import PasswordHasher

        ph = PasswordHasher()
        hash = ph.hash("s3kr3tp4ssw0rd")
        ph.verify(hash, "s3kr3tp4ssw0rd")
        """)


@importorskip('pytest')
def test_pytest_runner(pyi_builder):
    """
    Check if pytest runner builds correctly.
    """
    pyi_builder.test_source(
        """
        import pytest
        import sys
        sys.exit(pytest.main(['--help']))
        """)


@importorskip('eel')
def test_eel(pyi_builder):
    pyi_builder.test_source("import eel")


@importorskip('sentry_sdk')
def test_sentry(pyi_builder):
    pyi_builder.test_source(
        """
        import sentry_sdk
        sentry_sdk.init()
        """)


@importorskip('iminuit')
def test_iminuit(pyi_builder):
    pyi_builder.test_source("""
        from iminuit import Minuit
        """)


@importorskip('av')
def test_av(pyi_builder):
    pyi_builder.test_source("""
        import av
        """)


@importorskip('passlib')
@xfail(is_linux and is_py39 and not is_module_satisfies('passlib > 1.7.4'),
       reason='Passlib does not account for crypt() behavior change that '
              'was introduced in 3.9.x (python #39289).')
def test_passlib(pyi_builder):
    pyi_builder.test_source("""
        import passlib.apache
        """)


@importorskip('publicsuffix2')
def test_publicsuffix2(pyi_builder):
    pyi_builder.test_source("""
        import publicsuffix2
        publicsuffix2.PublicSuffixList()
        """)


@importorskip('pydivert')
def test_pydivert(pyi_builder):
    pyi_builder.test_source("""
        import pydivert
        pydivert.WinDivert.check_filter("inbound")
        """)


@importorskip('statsmodels')
@pytest.mark.skipif(not is_module_satisfies('statsmodels >= 0.12'),
                    reason='This has only been tested with statsmodels >= 0.12.')
def test_statsmodels(pyi_builder):
    pyi_builder.test_source("""
        import statsmodels.api as sm
        """)


@importorskip('win32ctypes')
@pytest.mark.skipif(not is_win, reason='pywin32-ctypes is supported only on Windows')
@pytest.mark.parametrize('submodule', ['win32api', 'win32cred', 'pywintypes'])
def test_pywin32ctypes(pyi_builder, submodule):
    pyi_builder.test_source(f"""
        from win32ctypes.pywin32 import {submodule}
        """)


@importorskip('pyproj')
@pytest.mark.skipif(not is_module_satisfies('pyproj >= 2.1.3'),
                    reason='The test supports only pyproj >= 2.1.3.')
def test_pyproj(pyi_builder):
    pyi_builder.test_source("""
        import pyproj
        tf = pyproj.Transformer.from_crs(
            7789,
            8401
        )
        result = tf.transform(
            xx=3496737.2679,
            yy=743254.4507,
            zz=5264462.9620,
            tt=2019.0
        )
        print(result)
        """)


@importorskip('pydantic')
def test_pydantic(pyi_builder):
    pyi_builder.test_source("""
        import datetime
        import pprint

        import pydantic


        class User(pydantic.BaseModel):
            id: int
            name: str = 'John Doe'
            signup_ts: datetime.datetime


        external_data = {'id': 'not an int', }
        try:
            User(**external_data)
        except pydantic.ValidationError as e:
            pprint.pprint(e.errors())
        """)


@requires('google-api-python-client >= 2.0.0')
def test_googleapiclient(pyi_builder):
    pyi_builder.test_source("""
        import os
        from googleapiclient import discovery, discovery_cache

        API_NAME = "youtube"
        API_VERSION = "v3"

        for file in os.listdir(discovery_cache.DISCOVERY_DOC_DIR): # Always up to date
            if file.startswith("youtube.v") and file.endswith(".json"):
                API_NAME, API_VERSION = file.split(".")[:2]
                break

        # developerKey can be any non-empty string
        yt = discovery.build(API_NAME, API_VERSION, developerKey=":)", static_discovery=True)
        """)


@importorskip('eth_typing')
def test_eth_typing(pyi_builder):
    pyi_builder.test_source("""
        import eth_typing
    """)


@importorskip("eth_utils")
def test_eth_utils_network(pyi_builder):
    pyi_builder.test_source("""
        import eth_utils.network
        eth_utils.network.name_from_chain_id(1)
    """)


@importorskip('plotly')
@importorskip('pandas')
def test_plotly(pyi_builder):
    pyi_builder.test_source("""
        import pandas as pd
        import plotly.express as px

        data = [(1, 1), (2, 1), (3, 5), (4, -3)]
        df = pd.DataFrame.from_records(data, columns=['col_1', 'col_2'])
        fig = px.scatter(df, x='col_1', y='col_2')
        """)


@pytest.mark.timeout(600)
@importorskip('dash')
def test_dash(pyi_builder):
    pyi_builder.test_source("""
        import dash
        from dash.dependencies import Input, Output

        app = dash.Dash(__name__)
        app.layout = dash.html.Div(
            [
                dash.dcc.Input(id='input_text', type='text', placeholder='input type text'),
                dash.html.Div(id='out-all-types'),
            ]
        )

        @app.callback(
            Output('out-all-types', 'children'),
            [Input('input_text', 'value')],
        )
        def cb_render(val):
            return val
        """)


@importorskip('dash')
def test_dash_table(pyi_builder):
    pyi_builder.test_source("""
        import dash

        app = dash.Dash(__name__)
        app.layout = dash.dash_table.DataTable(
            id='table',
            columns=[{'name': 'a', 'id': 'a'}, {'name': 'b', 'id': 'b'}],
            data=[{'a': 1, 'b': 2}, {'a': 3, 'b': 4}],
        )
        """)


@importorskip('dash')
@importorskip('dash_bootstrap_components')
def test_dash_bootstrap_components(pyi_builder):
    pyi_builder.test_source("""
        import dash
        import dash_bootstrap_components as dbc

        app = dash.Dash(external_stylesheets=[dbc.themes.BOOTSTRAP])
        alert = dbc.Alert([dash.html.H4('Well done!', className='alert-heading')])
        """)


@importorskip('blspy')
def test_blspy(pyi_builder):
    pyi_builder.test_source("""
        import blspy
        """)


@importorskip('flirpy')
def test_flirpy(pyi_builder):
    pyi_builder.test_source("""
        from flirpy.camera.lepton import Lepton

        print(Lepton.find_video_device())
        """)


@importorskip('office365')
def test_office365(pyi_builder):
    pyi_builder.test_source("""
        from office365.runtime.auth.providers.saml_token_provider import SamlTokenProvider

        provider = SamlTokenProvider("https://example.com", "bob", "bob's password", "")
        parameters = dict.fromkeys(["auth_url", "message_id", "username", "password", "created", "expires",
                                    "issuer", "serviceTokenUrl", "assertion_node"], "")

        provider._prepare_request_from_template("FederatedSAML.xml", parameters)
        provider._prepare_request_from_template("RST2.xml", parameters)
        provider._prepare_request_from_template("SAML.xml", parameters)
        """)


@importorskip('thinc')
def test_thinc(pyi_builder):
    pyi_builder.test_source("""
        from thinc.backends import numpy_ops
        """)


@importorskip('srsly')
def test_srsly(pyi_builder):
    pyi_builder.test_source("""
        import srsly
        """)


@importorskip('spacy')
def test_spacy(pyi_builder):
    pyi_builder.test_source("""
        import spacy
        """)


@importorskip('shotgun_api3')
def test_shotgun_api3(pyi_builder):
    pyi_builder.test_source("""
        import shotgun_api3
        """)


@importorskip('msoffcrypto')
def test_msoffcrypto(pyi_builder):
    pyi_builder.test_source("""
        import msoffcrypto
        """)


@importorskip('mariadb')
def test_mariadb(pyi_builder):
    pyi_builder.test_source("""
        import mariadb
        """)


@importorskip('dash_uploader')
def test_dash_uploader(pyi_builder):
    pyi_builder.test_source("""
        import dash_uploader
        """)


@importorskip('cloudscraper')
def test_cloudscraper(pyi_builder):
    pyi_builder.test_source("""
        import cloudscraper
        scraper = cloudscraper.create_scraper()
        """)


@importorskip('mnemonic')
def test_mnemonic(pyi_builder):
    pyi_builder.test_source("""
        import mnemonic
        mnemonic.Mnemonic("english")
        """)


@importorskip('pynput')
def test_pynput(pyi_builder):
    pyi_builder.test_source("""
        import pynput
        """)


@importorskip('pystray')
def test_pystray(pyi_builder):
    pyi_builder.test_source("""
        import pystray
        """)


@importorskip('rtree')
def test_rtree(pyi_builder):
    pyi_builder.test_source("""
        import rtree
        """)


@importorskip('pingouin')
def test_pingouin(pyi_builder):
    pyi_builder.test_source("""
        import pingouin
        """)


@importorskip('timezonefinder')
def test_timezonefinder(pyi_builder):
    pyi_builder.test_source("""
        from timezonefinder import TimezoneFinder
        TimezoneFinder()
        """)


@importorskip('uvicorn')
def test_uvicorn(pyi_builder):
    pyi_builder.test_source("""
        from uvicorn import lifespan, loops
        """)


@importorskip("langdetect")
def test_langdetect(pyi_builder):
    pyi_builder.test_source("""
        import langdetect
        print(langdetect.detect("this is a test"))
        """)


@importorskip("swagger_spec_validator")
def test_swagger_spec_validator(pyi_builder):
    pyi_builder.test_source("""
        from swagger_spec_validator.common import read_resource_file
        read_resource_file("schemas/v1.2/resourceListing.json")
        read_resource_file("schemas/v2.0/schema.json")
        """)


@requires('pythonnet < 3.dev')
@pytest.mark.skipif(not is_win, reason='pythonnet 2 does not support .Net Core, so its only supported by Windows')
def test_pythonnet2(pyi_builder):
    pyi_builder.test_source("""
        import clr
        """)


@requires('pythonnet >= 3.dev')
def test_pythonnet3(pyi_builder):
    pyi_builder.test_source("""
        from clr_loader import get_coreclr
        from pythonnet import set_runtime
        set_runtime(get_coreclr())  # Pick up and use any installed .NET runtime.

        import clr
        """)


if is_win:
    # This is a hack to prevent monkeypatch from interfering with PyQt5's additional PATH entries. See:
    # https://github.com/pyinstaller/pyinstaller/commit/b66c9021129e9e875ddd138a298ce542483dd6c9
    try:
        import PyQt5  # noqa: F401
    except ImportError:
        pass


@importorskip("qtmodern")
@importorskip("PyQt5")
def test_qtmodern(pyi_builder):
    pyi_builder.test_source("""
        import sys
        from PyQt5 import QtWidgets
        import qtmodern.styles
        import qtmodern.windows

        app = QtWidgets.QApplication(sys.argv)
        window = QtWidgets.QWidget()
        qtmodern.styles.dark(app)
        modern_window = qtmodern.windows.ModernWindow(window)
        modern_window.show()
        """)


@importorskip("platformdirs")
def test_platformdirs(pyi_builder):
    pyi_builder.test_source("""
        import platformdirs
        platformdirs.user_data_dir("FooApp", "Mr Foo")
        """)


@importorskip("websockets")
def test_websockets(pyi_builder):
    pyi_builder.test_source("import websockets")


@importorskip("tableauhyperapi")
def test_tableauhyperapi(pyi_builder):
    pyi_builder.test_source("""
        import tableauhyperapi
        """)


@importorskip("pymssql")
def test_pymssql(pyi_builder):
    pyi_builder.test_source("""
        import pymssql
        """)


@importorskip("branca")
def test_branca(pyi_builder):
    pyi_builder.test_source("""
        import branca
        """)


@importorskip("folium")
def test_folium(pyi_builder):
    pyi_builder.test_source("""
        import folium
        m = folium.Map(location=[0, 0], zoom_start=5)
        """)


@importorskip("comtypes")
@pytest.mark.skipif(not is_win, reason="comtypes is Windows only")
def test_comtypes_stream(pyi_builder):
    pyi_builder.test_source("""
        import pathlib
        import sys
        import comtypes.client

        module = comtypes.client.GetModule("shdocvw.dll")

        try:
            pathlib.Path(module.__file__).relative_to(sys._MEIPASS)
            raise SystemExit(f"Error: comtypes is writing inside the application: {module.__file__}")
        except ValueError:
            pass
    """)


@importorskip("metpy")
def test_metpy(pyi_builder):
    # Import metpy.plots, which triggers search for colortables data.
    pyi_builder.test_source("""
        import metpy.plots
        """)


@importorskip("pyvjoy")
def test_pyvjoy(pyi_builder):
    pyi_builder.test_source("""
        import pyvjoy
        """)


@importorskip("adbutils")
def test_adbutils(pyi_builder):
    # adbutils 0.15.0 renamed adbutils._utils.get_adb_exe() to adb_path()
    if is_module_satisfies("adbutils >= 0.15.0"):
        pyi_builder.test_source("""
            from adbutils._utils import adb_path; adb_path()
            """)
    else:
        pyi_builder.test_source("""
            from adbutils._utils import get_adb_exe; get_adb_exe()
            """)


@importorskip("apkutils")
def test_apkutils(pyi_builder):
    pyi_builder.test_source("""
        from apkutils import APK
    """)


@importorskip("pymediainfo")
def test_pymediainfo(pyi_builder):
    pyi_builder.test_source("""
        from pymediainfo import MediaInfo
        MediaInfo._get_library()  # Trigger search for shared library.
        """)


@importorskip("sacremoses")
def test_sacremoses(pyi_builder):
    pyi_builder.test_source("""
        import sacremoses
        """)


@importorskip("pypeteer")
def test_pypeteer(pyi_builder):
    pyi_builder.test_source("""
        import pypeteer
        print(pypeteer.version)
        """)


@importorskip("tzdata")
@pytest.mark.skipif(not is_py39 and not can_import_module('importlib_resources'),
                    reason='importlib_resources is required on python < 3.9.')
def test_tzdata(pyi_builder):
    pyi_builder.test_source("""
        import tzdata.zoneinfo  # hiddenimport

        try:
            import importlib.resources as importlib_resources
        except ImportError:
            import importlib_resources

        # This emulates time-zone data retrieval from tzdata, as peformed by
        # zoneinfo / backports.zoneinfo
        zone_name = "Europe/Ljubljana"

        components = zone_name.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        with importlib_resources.open_binary(package_name, resource_name) as fp:
            data = fp.read()

        print(data)
        """)


@importorskip("backports.zoneinfo")
@pytest.mark.skipif(is_win and not can_import_module('tzdata'),
                    reason='On Windows, backports.zoneinfo requires tzdata.')
def test_backports_zoneinfo(pyi_builder):
    pyi_builder.test_source("""
        from backports import zoneinfo
        tz = zoneinfo.ZoneInfo("Europe/Ljubljana")
        print(tz)
        """)


@importorskip("zoneinfo")
@pytest.mark.skipif(is_win and not can_import_module('tzdata'),
                    reason='On Windows, zoneinfo requires tzdata.')
def test_zoneinfo(pyi_builder):
    pyi_builder.test_source("""
        import zoneinfo
        tz = zoneinfo.ZoneInfo("Europe/Ljubljana")
        print(tz)
        """)


@importorskip("panel")
def test_panel(pyi_builder):
    pyi_builder.test_source("""
        import panel

        # Load the Ace extension to trigger lazy-loading of model
        panel.extension("ace")
        """)


@importorskip("pandas_flavor")
def test_pandas_flavor(pyi_builder):
    pyi_builder.test_source("""
        from pandas_flavor import register_dataframe_accessor

        @register_dataframe_accessor("dummy")
        class DummyAccessor:
            pass
    """)


@importorskip("pyviz_comms")
def test_pyviz_comms(pyi_builder):
    pyi_builder.test_source("""
        import pyviz_comms
        """)


@importorskip("pyphen")
def test_pyphen(pyi_builder):
    pyi_builder.test_source("""
        import pyphen
        """)


@importorskip("pandas")
@importorskip("plotly")
@importorskip("kaleido")
def test_kaleido(pyi_builder, tmp_path):
    output_file = tmp_path / "figure.png"
    pyi_builder.test_source("""
        import sys
        import plotly.express as px

        print("Creating figure...", file=sys.stderr)
        fig = px.scatter(px.data.iris(), x="sepal_length", y="sepal_width", color="species")

        output_filename = sys.argv[1]
        print(f"Saving figure to {output_filename!r}", file=sys.stderr)
        fig.write_image(output_filename)
    """, app_args=[str(output_file)])
    assert output_file.is_file()


@pytest.mark.skipif(is_win,
                    reason='On Windows, Cairo dependencies cannot be installed using Chocolatey.')
@importorskip("cairocffi")
def test_cairocffi(pyi_builder):
    pyi_builder.test_source("""
        import cairocffi
        """)


@pytest.mark.skipif(is_win,
                    reason='On Windows, Cairo dependencies cannot be installed using Chocolatey.')
@importorskip("cairosvg")
def test_cairosvg(pyi_builder):
    pyi_builder.test_source("""
        import cairosvg
        """)


@importorskip("ffpyplayer")
def test_ffpyplayer(pyi_builder):
    pyi_builder.test_source("""
        import ffpyplayer.player
        """)


@importorskip("cv2")
def test_cv2(pyi_builder):
    pyi_builder.test_source("""
        import cv2
        """)


# Requires OpenCV with enabled HighGUI
@importorskip("cv2")
def test_cv2_highgui(pyi_builder):
    from PyInstaller import isolated

    @isolated.decorate
    def _get_cv2_highgui_backend():
        import re

        import cv2

        # Find `GUI: <type>` line in OpenCV build information dump. This is available only in recent OpenCV versions;
        # in earlier versions, we would need to parse all subsequent backend entries, which is out of our scope here.
        pattern = re.compile(r'$\s*GUI\s*:\s*(?P<gui>\S+)\s*^', re.MULTILINE)
        info = cv2.getBuildInformation()
        m = pattern.search(info)
        if not m:
            return None

        return m.group('gui')

    has_gui = True
    backend = _get_cv2_highgui_backend()
    if backend is None:
        # We could not determine the backend from OpenCV information; fall back to the dist name
        if is_module_satisfies('opencv-python-headless'):
            has_gui = False
    elif backend == "NONE":
        has_gui = False

    if not has_gui:
        pytest.skip("OpenCV has no GUI support.")

    pyi_builder.test_source("""
        import cv2
        import numpy as np

        img = np.zeros((64, 64), dtype='uint8')
        cv2.imshow("Test", img)
        cv2.waitKey(1000)  # Wait a second
        """)


@importorskip("twisted")
def test_twisted_default_reactor(pyi_builder):
    pyi_builder.test_source("""
        from twisted.internet import reactor
        assert callable(reactor.listenTCP)
        """)


@importorskip("twisted")
def test_twisted_custom_reactor(pyi_builder):
    pyi_builder.test_source("""
        import sys
        if sys.platform.startswith("win") and sys.version_info >= (3,7):
            import asyncio
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        from twisted.internet import asyncioreactor
        asyncioreactor.install()
        from twisted.internet import reactor
        assert callable(reactor.listenTCP)
        """)


@importorskip("pygraphviz")
def test_pygraphviz_bundled_programs(pyi_builder):
    @isolated.decorate
    def _get_programs_info():
        import pathlib

        import pygraphviz

        # Check if this is pygraphviz >= 2.0
        try:
            pygraphviz_v2 = int(pygraphviz.__version__.split('.')[0]) >= 2
        except Exception:
            pygraphviz_v2 = False

        # Check if pygraphviz/bin directory exists
        try:
            import pygraphviz.bin
            bin_dir = pygraphviz.bin.__path__[0]
            bin_dir = pathlib.Path(bin_dir).resolve()
        except ImportError:
            bin_dir = None

        if pygraphviz_v2:
            # https://github.com/pygraphviz/pygraphviz/blob/pygraphviz-2.0/pygraphviz/agraph.py#L1334-L1343
            program_names = (
                "gc",
                "acyclic",
                "gvpr",
                "gvcolor",
                "ccomps",
                "sccmap",
                "tred",
                "unflatten",
            )
        else:
            # https://github.com/pygraphviz/pygraphviz/blob/pygraphviz-1.14/pygraphviz/agraph.py#L1330-L1348
            program_names = (
                "neato",
                "dot",
                "twopi",
                "circo",
                "fdp",
                "nop",
                "osage",
                "patchwork",
                "gc",
                "acyclic",
                "gvpr",
                "gvcolor",
                "ccomps",
                "sccmap",
                "tred",
                "sfdp",
                "unflatten",
            )

        # Resolve every program using pygraphviz's own resolver, and determine if executable is bundled with package
        # (PyPI wheel) or taken from system.
        program_info = {}
        g = pygraphviz.agraph.AGraph()
        for program_name in program_names:
            try:
                program_executable = g._get_prog(program_name)
            except Exception:
                continue

            program_path = pathlib.Path(program_executable).resolve()
            is_bundled = bool(bin_dir and bin_dir in program_path.parents)

            program_info[program_name] = is_bundled

        return program_info

    # Look up graphviz executable information, and require at least one executable to be successfully resolved.
    programs_info = _get_programs_info()
    assert programs_info

    app_args = []
    print("graphviz programs:", file=sys.stderr)
    for name, bundled in programs_info.items():
        print(f" - {name}, {'bundled' if bundled else 'system'}", file=sys.stderr)
        app_args.append(f"{name}:{int(bundled)}")

    # Test that the frozen application is using collected graphviz executables instead of system-installed ones.
    pyi_builder.test_source("""
        import sys
        import pathlib

        import pygraphviz

        if len(sys.argv) < 2:
            raise SystemExit("At least one program name needs to be provided!")

        top_level_app_dir = pathlib.Path(sys._MEIPASS).resolve()
        package_dir = pathlib.Path(pygraphviz.__path__[0]).resolve()

        print(f"Top-level application directory: {str(top_level_app_dir)!r}", file=sys.stderr)
        print(f"Package directory: {str(package_dir)!r}", file=sys.stderr)

        g = pygraphviz.agraph.AGraph()
        for arg in sys.argv[1:]:
            # Parse argument: "name:bundled", where bundled=<0|1>
            tokens = arg.split(':')
            assert len(tokens) == 2, "Invalid argument: should be in name:bundled format!"
            name = tokens[0]
            package_bundled = bool(int(tokens[1]))

            print(f"Checking: {name!r}, package-bundled: {package_bundled}", file=sys.stderr)

            program_path = pygraphviz.AGraph()._get_prog(name)
            program_path = pathlib.Path(program_path).resolve()

            print(f"Path: {str(program_path)!r}", file=sys.stderr)

            # Ensure the program is part of frozen application bundle
            assert top_level_app_dir in program_path.parents, \
                f"Path for program {name!r}, {str(program_path)!r} is not rooted in top-level application directory!"

            # If program was originally bundled with the package, ensure that this is still the case.
            if package_bundled:
                assert package_dir in program_path.parents, \
                    f"Path for program {name!r}, {str(program_path)!r} is not rooted in package directory!"
        """, app_args=app_args)


@importorskip("pygraphviz")
def test_pygraphviz_functional(pyi_builder, tmp_path):
    # Functional test for pygraphviz that tries to use different programs and output formats to ensure that graphviz
    # programs and plugins are properly collected.
    pyi_builder.test_source("""
        import sys
        import os
        import pygraphviz as pgv

        output_dir = sys.argv[1] if len(sys.argv) >= 2 else '.'

        print("Setting up graph...")
        G = pgv.AGraph(strict=False, directed=True)

        # Set default node attributes
        G.graph_attr["label"] = "Name of graph"
        G.node_attr["shape"] = "circle"
        G.edge_attr["color"] = "red"

        G.add_node("a")
        G.add_edge("b", "c")  # add edge (and the nodes)

        print("Dumping graph to string...")
        s = G.string()
        print(s)

        print("Test layout with default program (= neato)")
        G.layout()

        print("Test layout with 'dot' program")
        G.layout(prog="dot")

        print("Writing previously positioned graph to PNG file...")
        G.draw(os.path.join(output_dir, "file.png"))

        print("Using 'circo' to position, writing PS file...")
        G.draw(os.path.join(output_dir, "file.ps"), prog="circo")

        print("Done!")
        """, app_args=[str(tmp_path)])


@importorskip("pypsexec")
def test_pypsexec(pyi_builder):
    pyi_builder.test_source("""
        try:
            # pypsexec >= 0.4.0
            from pypsexec._paexec import paexec_out_stream
        except ImportError:
            # earlier versions
            from pypsexec.paexec import paexec_out_stream
        next(paexec_out_stream())
        """)


@importorskip("mimesis")
def test_mimesis(pyi_builder):
    pyi_builder.test_source("""
        from mimesis import Address
        Address().address()
        """)


@importorskip('orjson')
def test_orjson(pyi_builder):
    pyi_builder.test_source("""
        import orjson
        """)


@importorskip('altair')
def test_altair(pyi_builder):
    pyi_builder.test_source("""
        import altair
        """)


@importorskip('fabric')
def test_fabric(pyi_builder):
    pyi_builder.test_source("""
        import fabric
        """)


@importorskip('cassandra')
def test_cassandra(pyi_builder):
    pyi_builder.test_source("""
        import cassandra
        """)


@importorskip('gitlab')
def test_gitlab(pyi_builder):
    pyi_builder.test_source("""
        import gitlab
        """)


@importorskip('graphql_query')
def test_graphql_query(pyi_builder):
    pyi_builder.test_source("""
        from graphql_query import Operation, Query
        hero = Query(name="hero", fields=["name"])
        operation = Operation(type="query", queries=[hero])
        print(operation.render())
        """)


@importorskip('shapely')
def test_shapely(pyi_builder):
    pyi_builder.test_source("""
        from shapely.geometry import Point
        patch = Point(0.0, 0.0).buffer(10.0)
        print(patch.area)
        """)


@importorskip('lark')
def test_lark(pyi_builder):
    pyi_builder.test_source("""
        import lark
        parser = lark.Lark('''
            value: "true"
            %import common.SIGNED_NUMBER''',
            start='value')
    """)


@importorskip('stdnum')
def test_stdnum_iban(pyi_builder):
    pyi_builder.test_source("""
        import stdnum.iban
    """)


@importorskip('numcodecs')
def test_numcodecs(pyi_builder):
    pyi_builder.test_source("""
        # numcodecs uses multiprocessing
        import multiprocessing
        multiprocessing.freeze_support()
        from numcodecs import Blosc
    """)


@importorskip('pypemicro')
def test_pypemicro(pyi_builder):
    pyi_builder.test_source("""
        from pypemicro import PyPemicro
        assert PyPemicro.get_pemicro_lib()
    """)


@importorskip('sounddevice')
def test_sounddevice(pyi_builder):
    pyi_builder.test_source("""
        import sounddevice
    """)


@importorskip('soundfile')
def test_soundfile(pyi_builder):
    pyi_builder.test_source("""
        import soundfile
    """)


@importorskip('limits')
def test_limits(pyi_builder):
    pyi_builder.test_source("""
        import limits
    """)


@pytest.mark.skipif(is_win,
                    reason='On Windows, Weasyprint dependencies cannot be installed using Chocolatey.')
@importorskip("weasyprint")
def test_weasyprint(pyi_builder):
    pyi_builder.test_source("""
        import weasyprint
        """)


@importorskip("great_expectations")
def test_great_expectations(pyi_builder):
    # Reproduce the error from pyinstaller/pyinstaller-hooks-contrib#445
    pyi_builder.test_source("""
        from great_expectations.render.view import view
        v = view.DefaultJinjaView()
        """)


@importorskip('pyshark')
def test_pyshark(pyi_builder):
    pyi_builder.test_source(
        """
        import pyshark
        #capture = pyshark.FileCapture('/tmp/networkpackages.cap')
        #data = [print x for x in capture]
        #print(data)
        """
    )


@importorskip('PyQt5')
@importorskip('pyqtgraph')
def test_pyqtgraph(pyi_builder):
    pyi_builder.test_source(
        """
        import pyqtgraph.graphicsItems.PlotItem
        import pyqtgraph.graphicsItems.ViewBox.ViewBoxMenu
        import pyqtgraph.imageview.ImageView
        """
    )


@importorskip('PyQt5')
@importorskip('pyqtgraph')
def test_pyqtgraph_colormap(pyi_builder):
    pyi_builder.test_source(
        """
        import pyqtgraph.colormap
        assert pyqtgraph.colormap.listMaps()
        """
    )


@importorskip('PyQt5')
@importorskip('pyqtgraph')
def test_pyqtgraph_remote_graphics_view(pyi_builder):
    pyi_builder.test_source(
        """
        import sys
        import os
        import signal

        from PyQt5 import QtCore, QtWidgets
        import pyqtgraph

        # Multiprocessing is used internally by pyqtgraph.multiprocess
        import multiprocessing
        multiprocessing.freeze_support()

        # pyqtgraph.multiprocess also uses a subprocess.Popen() to spawn its
        # sub-process, so we need to restore _MEIPASS2 to prevent the executable
        # to unpacking itself again in the subprocess.
        os.environ['_MEIPASS2'] = sys._MEIPASS

        # Create a window with remote graphics view
        app = QtWidgets.QApplication(sys.argv)
        signal.signal(signal.SIGINT, signal.SIG_DFL)

        window = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(window)
        remote_view = pyqtgraph.widgets.RemoteGraphicsView.RemoteGraphicsView()
        layout.addWidget(remote_view)

        window.show()

        # Quit after a second
        QtCore.QTimer.singleShot(1000, app.exit)

        sys.exit(app.exec_())
        """
    )


@importorskip('hydra')
def test_hydra(pyi_builder):
    config_file = pathlib.Path(__file__).parent / 'data' / 'test_hydra' / 'config.yaml'

    pyi_builder.test_source(
        """
        import os

        import hydra
        from omegaconf import DictConfig, OmegaConf

        config_path = os.path.join(os.path.dirname(__file__), 'conf')

        @hydra.main(version_base=None, config_path=config_path, config_name="config")
        def my_app(cfg):
            assert cfg.test_group.secret_string == 'secret'
            assert cfg.test_group.secret_number == 123

        if __name__ == "__main__":
            my_app()
        """,
        pyi_args=['--add-data', f"{config_file}:conf"]
    )


@importorskip('pywintypes')
def test_pywintypes(pyi_builder):
    pyi_builder.test_source("""
        import pywintypes
        """)


@importorskip('pythoncom')
def test_pythoncom(pyi_builder):
    pyi_builder.test_source("""
        import pythoncom
        """)


@importorskip('spiceypy')
def test_spiceypy(pyi_builder):
    pyi_builder.test_source("""
        import spiceypy
    """)


@importorskip('discid')
def test_discid(pyi_builder):
    pyi_builder.test_source(
        """
        import os
        import sys

        # Basic import check
        import discid

        # Check that shared library is in fact collected into application bundle.
        # We expect the hook to collect it to top-level directory (sys._MEIPASS).
        import discid.libdiscid
        lib_name = discid.libdiscid._LIB_NAME

        lib_file = os.path.join(sys._MEIPASS, lib_name)
        assert os.path.isfile(lib_file), f"Shared library {lib_name} not collected to _MEIPASS!"
        """
    )


@importorskip('exchangelib')
def test_exchangelib(pyi_builder):
    pyi_builder.test_source("""
        import exchangelib
    """)


@importorskip('cftime')
def test_cftime(pyi_builder):
    pyi_builder.test_source("""
        import cftime
    """)


@importorskip('netCDF4')
def test_netcdf4(pyi_builder):
    pyi_builder.test_source("""
        import netCDF4
    """)


@importorskip('charset_normalizer')
def test_charset_normalizer(pyi_builder):
    pyi_builder.test_source("""
        import base64
        import charset_normalizer
        message = base64.b64decode(b"yUCEmYWBlIWEQIFAhJmFgZRAloZAgUCUlpmFQKKFlaKJgpOFQJeBg5KBh4U=")
        print(charset_normalizer.from_bytes(message).best())
    """)


@importorskip('cf_units')
def test_cf_units(pyi_builder):
    pyi_builder.test_source("""
        import cf_units
    """)


@importorskip('compliance_checker')
def test_compliance_checker(pyi_builder):
    # The test file - taken from the package's own test data/examples. Use an .nc file instead of .cdl one, because
    # loading the latter requires ncgen utility to be available on the system.
    pkg_path = get_module_attribute('compliance_checker', '__path__')[0]
    input_file = pathlib.Path(pkg_path) / 'tests' / 'data' / 'bad-trajectory.nc'
    assert input_file.is_file(), f"Selected test file, {input_file!s} does not exist! Fix the test!"

    pyi_builder.test_source("""
        import os
        import sys
        import json

        import compliance_checker
        import compliance_checker.runner

        input_file = sys.argv[1]

        # Load all available checker classes
        check_suite = compliance_checker.runner.CheckSuite()
        check_suite.load_all_available_checkers()

        # Run cf and adcc checks
        return_value, errors = compliance_checker.runner.ComplianceChecker.run_checker(
            input_file,
            checker_names=['cf', 'acdd'],
            verbose=False,
            criteria='normal',
            output_filename='-',
            output_format='json')

        # We do not really care about validation results, just that validation finished without raising any exceptions.
        print("Return value:", return_value)
        print("Errors occurred:", errors)
    """, app_args=[str(input_file)])


@importorskip('nbt')
def test_nbt(pyi_builder):
    pyi_builder.test_source("""
        import nbt
    """)


@importorskip('minecraft_launcher_lib')
def test_minecraft_launcher_lib(pyi_builder):
    pyi_builder.test_source(
        '''
        import minecraft_launcher_lib
        assert isinstance(minecraft_launcher_lib.utils.get_library_version(), str)
        '''
    )


@importorskip('imageio')
def test_imageio(pyi_builder):
    pyi_builder.test_source("""
        import imageio.v3 as iio
        import numpy as np

        image = np.arange(60, dtype=np.uint8).reshape(4, 5, 3)
        encoded = iio.imwrite("<bytes>", image, extension=".png")
        np.testing.assert_array_equal(iio.imread(encoded, extension=".png"), image)
        """)


@importorskip('moviepy')
def test_moviepy(pyi_builder):
    # `moviepy.editor` tries to access the `moviepy.video.fx` and `moviepy.audio.fx` plugins/modules via the
    # `moviepy.video.fx.all` and `moviepy.video.fx.all` modules, which in turn programmatically import and
    # forward all corresponding submodules.
    #
    # `moviepy.editor` was removed in moviepy 2.x, and now all imports go through `moviepy`. The `moviepy.video.fx.all`
    # and `moviepy.video.fx.all` modules with their programmatic imports seem to be gone as well... So turn this into
    # a basic import test with 2.x series.
    if is_module_satisfies('moviepy >= 2.0.0'):
        pyi_builder.test_source("""
            import moviepy
        """)
    else:
        pyi_builder.test_source("""
            import moviepy.editor
        """)


@importorskip('customtkinter')
def test_customtkinter(pyi_builder):
    pyi_builder.test_source("""
        import customtkinter
    """)


@importorskip('pylibmagic')
def test_pylibmagic(pyi_builder):
    pyi_builder.test_source("""
        import pylibmagic
        import os
        import sys

        bundle_dir = os.path.normpath(sys._MEIPASS)
        pylibmagic_data_path = f"{bundle_dir}/pylibmagic"

        files_to_assert = ["magic.mgc"]
        if sys.platform == 'darwin':
            files_to_assert.append("libmagic.1.dylib")
        elif sys.platform.startswith('linux'):
            files_to_assert.append("libmagic.so.1")

        for file in files_to_assert:
            assert os.path.isfile(f"{pylibmagic_data_path}/{file}"), \
                f"The {file} was not collected to _MEIPASS!"
    """)


@importorskip('fastmcp')
def test_fastmcp(pyi_builder):
    pyi_builder.test_source("""
        import fastmcp
    """)


@importorskip('fastparquet')
def test_fastparquet(pyi_builder):
    pyi_builder.test_source("""
        import fastparquet
    """)


@importorskip('librosa')
def test_librosa(pyi_builder):
    pyi_builder.test_source("""
        import librosa

        # Requires intervals.msgpack data file
        import librosa.core.intervals

        # Requires example files on import
        import librosa.util.files
    """)


@importorskip('librosa')
def test_librosa_util_function(pyi_builder):
    # Test that functions from `librosa.util` that use `numba` vectorization can be run in frozen application.
    pyi_builder.test_source("""
        import librosa.util
        import numpy as np

        x = np.array([1, 0, 1, 2, -1, 0, -2, 1])
        result = librosa.util.localmin(x)
        expected = np.array([False,  True, False, False,  True, False,  True, False])
        assert (result == expected).all()
    """)


@importorskip('sympy')
def test_sympy(pyi_builder):
    pyi_builder.test_source("""
        import sympy
    """)


@importorskip('bokeh')
def test_bokeh(pyi_builder):
    pyi_builder.test_source("""
        import bokeh
    """)


@importorskip('xyzservices')
def test_xyzservices(pyi_builder):
    pyi_builder.test_source("""
        import xyzservices.providers
        print(xyzservices.providers.CartoDB)
    """)


@importorskip('mistune')
def test_mistune(pyi_builder):
    pyi_builder.test_source("""
        import mistune
    """)


@importorskip('openapi_schema_validator')
def test_openapi_schema_validator(pyi_builder):
    pyi_builder.test_source("""
        import openapi_schema_validator

        openapi_schema_validator.validate('spam', {'type': 'string'})
    """)


@importorskip('openapi_spec_validator')
def test_openapi_spec_validator(pyi_builder):
    pyi_builder.test_source("""
        import openapi_spec_validator

        info = {'title': 'Spam', 'version': '1.0'}
        openapi_spec_validator.validate({'swagger': '2.0', 'info': info, 'paths': {}})
        openapi_spec_validator.validate({'openapi': '3.0.3', 'info': info, 'paths': {}})
        openapi_spec_validator.validate({'openapi': '3.1.0', 'info': info, 'paths': {}})
    """)


@importorskip('jsonschema')
def test_jsonschema(pyi_builder):
    pyi_builder.test_source("""
        import jsonschema

        # Sample schema
        schema = {
            "type" : "object",
            "properties" : {
                "price" : {"type" : "number"},
                "name" : {"type" : "string"},
            },
        }

        jsonschema.validate(instance={"name" : "Eggs", "price" : 3.38}, schema=schema)

        try:
            jsonschema.validate(instance={"name" : "Eggs", "price" : "Invalid"}, schema=schema)
        except jsonschema.ValidationError as e:
            print(f"Validation error: {e}")
    """)


@importorskip('psutil')
def test_psutil(pyi_builder):
    pyi_builder.test_source("""
        import psutil
    """)


@importorskip('litestar')
def test_litestar(pyi_builder):
    pyi_builder.test_source("""
        from litestar import Litestar, get
        from litestar.testing import TestClient
        from typing import Dict, Any


        @get("/sync", sync_to_thread=False)
        def sync_hello_world() -> Dict[str, Any]:
            return {"hello": "world"}


        app = Litestar(route_handlers=[sync_hello_world])
        client = TestClient(app)
        response = client.get("/sync")
        assert response.status_code == 200
        assert response.json() == {"hello": "world"}
    """)


@importorskip('lingua')
def test_lingua_language_detector(pyi_builder):
    pyi_builder.test_source("""
        from lingua import Language, LanguageDetectorBuilder

        languages = [Language.ENGLISH, Language.FRENCH, Language.GERMAN, Language.SPANISH]
        detector = LanguageDetectorBuilder.from_languages(*languages).build()

        assert detector.detect_language_of("languages are awesome") == Language.ENGLISH
    """)


@importorskip('opencc')
def test_opencc(pyi_builder):
    pyi_builder.test_source("""
        import opencc

        cc = opencc.OpenCC('s2t')

        assert cc.convert('开放中文转换') == '開放中文轉換'
    """)


@importorskip('jieba')
def test_jieba(pyi_builder):
    pyi_builder.test_source("""
        import jieba

        assert jieba.lcut('我来到北京清华大学') == ['我', '来到', '北京', '清华大学']
    """)


@importorskip('simplemma')
def test_simplemma(pyi_builder):
    pyi_builder.test_source("""
        import simplemma

        assert simplemma.lemmatize('tests', lang='en') == 'test'
    """)


@importorskip('wordcloud')
def test_wordcloud(pyi_builder):
    pyi_builder.test_source("""
        import wordcloud

        wordcloud.WordCloud().generate('test')
    """)


@importorskip('eng_to_ipa')
def test_eng_to_ipa(pyi_builder):
    pyi_builder.test_source("""
        import eng_to_ipa
    """)


@importorskip('mecab')
def test_mecab(pyi_builder):
    pyi_builder.test_source("""
        import mecab

        mecab.MeCab()
    """)


@importorskip('khmernltk')
def test_khmernltk(pyi_builder):
    pyi_builder.test_source("""
        import khmernltk
    """)


@importorskip('pycrfsuite')
def test_pycrfsuite(pyi_builder):
    pyi_builder.test_source("""
        import pycrfsuite
    """)


@importorskip('pymorphy3')
def test_pymorphy3(pyi_builder):
    # Language availability depends on installed packages.
    available_languages = []
    if can_import_module('pymorphy3_dicts_ru'):
        available_languages.append('ru')
    if can_import_module('pymorphy3_dicts_uk'):
        available_languages.append('uk')

    pyi_builder.test_source("""
        import sys
        import pymorphy3

        languages = sys.argv[1:]
        print(f"Languages to test: {languages}")

        for language in languages:
            pymorphy3.MorphAnalyzer(lang=language)
    """, app_args=available_languages)


@importorskip('sudachipy')
@importorskip('sudachidict_small')
@importorskip('sudachidict_core')
@importorskip('sudachidict_full')
def test_sudachipy(pyi_builder):
    pyi_builder.test_source("""
        from sudachipy import Dictionary

        Dictionary(dict='small').create()
        Dictionary(dict='core').create()
        Dictionary(dict='full').create()
    """)


@importorskip('laonlp')
def test_laonlp(pyi_builder):
    pyi_builder.test_source("""
        import laonlp
    """)


@importorskip('pythainlp')
def test_pythainlp(pyi_builder):
    pyi_builder.test_source("""
        import pythainlp
    """)


@importorskip('gmsh')
def test_gmsh(pyi_builder):
    pyi_builder.test_source("""
        import gmsh
    """)


@importorskip('sspilib')
def test_sspilib(pyi_builder):
    pyi_builder.test_source("""
        import sspilib

        cred = sspilib.UserCredential(
            "username@DOMAIN.COM",
            "password",
        )

        ctx = sspilib.ClientSecurityContext(
            credential=cred,
            target_name="host/server.domain.com",
        )

        print(ctx)
    """)


@importorskip('rlp')
def test_rlp(pyi_builder):
    pyi_builder.test_source("""
        import rlp
    """)


@importorskip('eth_rlp')
def test_eth_rlp(pyi_builder):
    pyi_builder.test_source("""
        import eth_rlp
    """)


@importorskip('z3c.rml')
def test_z3c_rml_rml2pdf(pyi_builder):
    pyi_builder.test_source("""
        from z3c.rml import rml2pdf

        rml = '''
        <!DOCTYPE document SYSTEM "rml.dtd" >
        <document filename="test.pdf">
          <template showBoundary="1">
            <!--Debugging is now turned on, frame outlines -->
            <!--will appear on the page -->
            <pageTemplate id="main">
              <!-- two frames are defined here: -->
              <frame id="first" x1="100" y1="400" width="150" height="200" />
              <frame id="second" x1="300" y1="400" width="150" height="200" />
            </pageTemplate>
          </template>
          <stylesheet><!-- still empty...--></stylesheet>
          <story>
            <para>Welcome to RML.</para>
          </story>
        </document>
        '''

        pdf_bytes = rml2pdf.parseString(rml)
    """)


# Ensure that the freetype shared library is bundled with the frozen application, and that it is being used (as opposed
# to the system copy).
@importorskip('freetype')
def test_freetype(pyi_builder):
    if (is_darwin or is_win) or not importable('psutil'):
        # This is the original variant of the test, which we need to keep around due to the fact that on macOS, `psutil`
        # does not provide the `memory_maps()` function, so we cannot use it to inspect loaded shared libraries.
        # Therefore, we inspect the library path as indicated by the `freetype.FT_Library_filename` variable; even if
        # `ctypes.util.find_library()` fallback were used by `freetype` to load the shared library (for example, when
        # using Homebrew-installed `freetype-py` instead of PyPI wheels), on macOS, that function resolves full library
        # path (in contrast to other POSIX platforms, where it resolves only the basename).
        #
        # On Windows, we can use either variant of the test, as `psutil.memory_maps()` is available, and
        # `ctypes.util.find_library()` resolves full library paths.
        pyi_builder.test_source("""
            import sys
            import pathlib

            import freetype

            # First, check that freetype.FT_Library_filename is an absolute path; otherwise, it is likely using
            # basename-only ctypes fallback.
            ft_library_file = pathlib.Path(freetype.FT_Library_filename)
            print(f"FT library file (original): {ft_library_file}", file=sys.stderr)
            assert ft_library_file.is_absolute(), "FT library file is not an absolute path!"

            # Check that fully-resolved freetype.FT_Library_filename is anchored in fully-resolved frozen application
            # directory.
            app_dir = pathlib.Path(__file__).resolve().parent
            print(f"Application directory: {app_dir}", file=sys.stderr)
            ft_library_path = pathlib.Path(ft_library_file).resolve()
            print(f"FT library file (resolved): {ft_library_path}", file=sys.stderr)
            assert app_dir in ft_library_path.parents, "FT library is not bundled with frozen application!"
        """)
    else:
        # POSIX variant of the test that uses `psutil` for inspecting loaded shared libraries.
        pyi_builder.test_source("""
            import os
            import pathlib
            import sys

            import psutil

            proc = psutil.Process(os.getpid())

            libs_before = [pathlib.Path(lib.path) for lib in proc.memory_maps()]

            print("Importing freetype...", file=sys.stderr)
            import freetype

            libs_after = [pathlib.Path(lib.path) for lib in proc.memory_maps()]

            libs_new = sorted(set(libs_after) - set(libs_before))
            print("Shared libraries loaded during freetype import:", file=sys.stderr)
            for lib in libs_new:
                print(f" * {lib}", file=sys.stderr)

            libs_freetype = [lib for lib in libs_new if 'freetype' in lib.name]
            assert len(libs_freetype) >= 1, "No library with 'freetype' in name found!"

            app_dir = pathlib.Path(__file__).parent.resolve()
            for lib_path in libs_freetype:
                lib_path = lib_path.resolve()
                assert app_dir in lib_path.parents, f"{lib_path} is not rooted in top-level application directory!"
        """)


@importorskip('vaderSentiment')
def test_vadersentiment(pyi_builder):
    pyi_builder.test_source("""
        import vaderSentiment.vaderSentiment
        vaderSentiment.vaderSentiment.SentimentIntensityAnalyzer()
    """)


@requires('langchain < 1.0')
def test_langchain_llm_summarization_checker(pyi_builder):
    pyi_builder.test_source("""
        import langchain.chains.llm_summarization_checker.base
    """)


# In langchain 1.0.0, the old API was moved into langchain-classic package.
@requires('langchain-classic >= 1.0')
def test_langchain_classic_llm_summarization_checker(pyi_builder):
    pyi_builder.test_source("""
        import langchain_classic.chains.llm_summarization_checker.base
    """)


@requires('langchain >= 1.0')
@requires('langchain-ollama')
def test_langchain_with_ollama(pyi_builder):
    pyi_builder.test_source("""
        import time

        import httpx  # for httpx.ConnectError
        from langchain.chat_models import init_chat_model

        model = init_chat_model("ollama:gemma3:1b")  # requires langchain-ollama

        try:
            start_time = time.time()
            print("Invoking model...")
            response = model.invoke("What is LangChain?")
            elapsed = time.time() - start_time
            print(f"Answer took {elapsed:.1f} seconds:")
        except httpx.ConnectError:
            # Gracefully handle the situation where local instance of ollama is not running - this should be the usual
            # case with this test running on PyInstaller's CI.
            #
            # If you want to set up a local instance for complete test, see:
            # https://github.com/ollama/ollama?tab=readme-ov-file#ollama
            print("Local instance of ollama does not seem to be running - exiting!")
            raise SystemExit(0)

        for block in response.content_blocks:
            if block["type"] == "reasoning":
                print(block.get("reasoning"))
            elif block["type"] == "text":
                print(block.get("text"))
    """)


@importorskip('seedir')
def test_seedir(pyi_builder):
    pyi_builder.test_source("""
        import seedir
    """)


@importorskip('PyTaskbar')
@pytest.mark.skipif(not is_win, reason='PyTaskbar is supported only on Windows')
def test_PyTaskbar(pyi_builder):
    pyi_builder.test_source("""
            import PyTaskbar
        """)


@importorskip('celpy')
def test_celpy(pyi_builder):
    pyi_builder.test_source("""
        import celpy
    """)


@importorskip('pygwalker')
def test_pygwalker(pyi_builder):
    pyi_builder.test_source("""
        import pygwalker
    """)


@importorskip('pypylon')
def test_pypylon(pyi_builder):
    pyi_builder.test_source("""
        from pypylon import pylon
    """)


@importorskip('osgeo')
def test_osgeo(pyi_builder):
    # Setting GDAL_DATA is the job of the rthook
    pyi_builder.test_source("""
        from osgeo import osr, gdal
        sr = osr.SpatialReference()
        sr.ImportFromEPSG(4326)
        assert(sr.EPSGTreatsAsLatLong())
        assert(gdal.GetConfigOption('GDAL_DATA'))
    """)


@importorskip('falcon')
def test_falcon(pyi_builder):
    # https://github.com/falconry/falcon/blob/v3.1.3/examples/things.py
    pyi_builder.test_source("""
        import falcon
    """)


@importorskip('iso639')
def test_iso639(pyi_builder):
    pyi_builder.test_source("""
        from iso639 import Lang
        test = Lang("en")
    """)


# Basic JIT test with numba
@importorskip('numba')
def test_numba_jit(pyi_builder):
    pyi_builder.test_source("""
        import numba

        @numba.jit
        def f(x, y):
            return x + y

        assert f(1, 2) == 3
    """)


# Basic import test with new type system enabled (numba >= 0.61).
# Ideally, we would repeat the above `test_numba_jit`, but at the time of writing (numba 0.61.0rc2) it does not seem to
# work even when unfrozen.
# In numba 0.62.0, the new type system was removed, so trying to enable it results in an error.
@importorskip('numba')
@pytest.mark.skipif(
    not is_module_satisfies('numba >= 0.61.0rc1, < 0.62.0rc1'),
    reason="Requires numba >= 0.61.0, < 0.62.0."
)
def test_numba_new_type_system(pyi_builder):
    pyi_builder.test_source("""
        import os
        os.environ['NUMBA_USE_LEGACY_TYPE_SYSTEM'] = '0'
        import numba
    """)


# Check that `numba.cloudpickle.cloudpickle_fast` is collected even if it is not directly imported anywhere.
@importorskip('numba')
def test_numba_cloudpickle_fast(pyi_builder):
    pyi_builder.test_source("""
        # Assume the application or its dependencies import numba somewhere.
        import numba

        # Simulate indirect import of `numba.cloudpickle.cloudpickle_fast`that would happen during data unpickling.
        import importlib
        modname = "numba.cloudpickle.cloudpickle_fast"
        mod = importlib.import_module(modname)
    """)


# Check that `cloudpickle.cloudpickle_fast` is collected even if it is not directly imported anywhere.
@importorskip('cloudpickle')
def test_cloudpickle_fast(pyi_builder):
    pyi_builder.test_source("""
        # Assume the application or its dependencies import cloudpickle somewhere.
        import cloudpickle

        # Simulate indirect import of `cloudpickle.cloudpickle_fast`that would happen during data unpickling.
        import importlib
        modname = "cloudpickle.cloudpickle_fast"
        mod = importlib.import_module(modname)
    """)


# Check if pptx template is included
@importorskip('pptx')
def test_pptx(pyi_builder):
    pyi_builder.test_source("""
        import pptx
        pptx.Presentation()
    """)


@importorskip('opentelemetry.sdk')
def test_opentelemetry(pyi_builder):
    # Basic tracer example, taken from
    # https://github.com/open-telemetry/opentelemetry-python/blob/main/docs/examples/basic_tracer/basic_trace.py
    pyi_builder.test_source("""
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import (
            BatchSpanProcessor,
            ConsoleSpanExporter,
        )

        trace.set_tracer_provider(TracerProvider())
        trace.get_tracer_provider().add_span_processor(
            BatchSpanProcessor(ConsoleSpanExporter())
        )
        tracer = trace.get_tracer(__name__)
        with tracer.start_as_current_span("foo"):
            print("Hello world!")
    """)


# Basic test for cryptography package
@importorskip('cryptography')
def test_cryptography(pyi_builder):
    pyi_builder.test_source("""
        from cryptography.fernet import Fernet

        key = Fernet.generate_key()
        f = Fernet(key)

        token = f.encrypt(b"This is test.")
        print(f"Encrypted message: {token}")

        print(f"Decrypted message: {f.decrypt(token)}")
    """)


@importorskip('xarray')
def test_xarray(pyi_builder):
    pyi_builder.test_source("""
        import xarray as xr
        import numpy as np

        data = xr.DataArray(
            np.random.randn(2, 3),
            dims=("x", "y"),
            coords={"x": [10, 20]},
        )
        print(data)
    """)


# Shows that we need to collect `xarray.chunkmanagers` entry point.
# See: https://github.com/pyinstaller/pyinstaller/issues/8786
@importorskip('xarray')
@importorskip('dask')  # requires dask for default 'dask' chunk manager to become available
def test_xarray_chunk(pyi_builder):
    pyi_builder.test_source("""
        import xarray as xr
        import numpy as np

        v = xr.Variable(dims=("T",), data=np.random.randn(10)).chunk()
    """)


# Test that we can import `dask.array` when `jinja2` is also available. In this case, `dask.array.core` ends up loading
# template files from `dask.widgets.templates`. Requires `numpy` (or `dask[array]`) for `dask.array` to be importable,
# and `jinja2` (`dask[diagnostics]`) for template files to become mandatory.
@importorskip('dask')
@importorskip('jinja2')
@importorskip('numpy')
def test_dask_array(pyi_builder):
    pyi_builder.test_source("""
        import dask.array
    """)


# Basic test for dask's `distributed` package, based on quickstart example from their documentation.
@importorskip('distributed')
def test_dask_distributed(pyi_builder):
    pyi_builder.test_source("""
        import multiprocessing
        from dask.distributed import Client

        def process():
            client = Client()

            def square(x):
                return x ** 2

            def neg(x):
                return -x

            A = client.map(square, range(10))
            B = client.map(neg, A)

            total = client.submit(sum, B)
            return total.result()

        if __name__ == '__main__':
            multiprocessing.freeze_support()
            result = process()
            assert result == -285
    """)


@importorskip('tables')
def test_pytables(pyi_builder):
    # NOTE: run_from_path=True prevents `pyi_builder` from completely clearing the `PATH` environment variable. At the
    # time of writing, `cpu_info` (used by PyTables) raises error if `PATH` is missing from `os.environ`.
    pyi_builder.test_source("""
        # `tables` uses cpu_info package during initialization, which in turn uses `multiprocessing`, so we need to call
        # `multiprocessing.freeze_support()` before importing `tables`.
        import multiprocessing
        multiprocessing.freeze_support()

        import tables
    """, run_from_path=True)


@importorskip('schwifty')
def test_schwifty(pyi_builder):
    pyi_builder.test_source("""
        import schwifty

        iban = schwifty.IBAN('DE89 3704 0044 0532 0130 00')
        print(iban.country_code)
        print(iban.bank_code)
        print(iban.account_code)
    """)


@importorskip('eccodes')
def test_eccodes_gribapi(pyi_builder):
    pyi_builder.test_source("""
        import sys
        import os
        import pathlib

        # With eccodes 2.37.0, eccodes needs to be imported before gribapi to avoid circular imports.
        import eccodes

        # Basic import test
        import gribapi

        # Ensure that the eccodes shared library is bundled with the frozen application.
        import gribapi.bindings

        print(f"gribapi.bindings.library_path={gribapi.bindings.library_path}")

        library_path = gribapi.bindings.library_path
        if os.path.basename(library_path) == library_path:
            # Only library basename is given - assume this is a system-wide copy that was collected
            # into top-level application directory and loaded via `findlibs.find()`/`ctypes`.
            expected_library_file = os.path.join(
                sys._MEIPASS,
                library_path,
            )
            if not os.path.isfile(expected_library_file):
                raise RuntimeError(f"Shared library {expected_library_file!s} not found!")
        else:
            # Absolute path; check that it is rooted in top-level application directory. This covers all valid locations
            # as per https://github.com/ecmwf/eccodes-python/blob/2.37.0/gribapi/bindings.py#L61-L64,
            #  - sys._MEIPASS/eccodes
            #  - sys._MEIPASS/eccodes.libs
            #  - sys._MEIPASS/eccodes/.dylibs
            # as well as sys._MEIPASS itself (in case system-wide copy was collected into top-level application
            # directory but is reported with full path instead of just basename due to our override of `findlibs.find()`
            # via run-time hook).
            if pathlib.PurePath(sys._MEIPASS) not in pathlib.PurePath(library_path).parents:
                raise RuntimeError(
                    f"Shared library path {library_path} is not rooted in top-level application directory!"
                )
    """)


@importorskip('dbus_fast')
def test_dbus_fast(pyi_builder):
    pyi_builder.test_source("""
        import os
        import sys
        import asyncio
        import json

        from dbus_fast import Message, MessageType
        from dbus_fast.aio import MessageBus


        async def main():
            # Connect to bus
            try:
                bus = await MessageBus().connect()
            except Exception as e:
                print(f"Could not connect to bus: {e}")
                return

            # List all available names
            reply = await bus.call(
                Message(
                    destination="org.freedesktop.DBus",
                    path="/org/freedesktop/DBus",
                    interface="org.freedesktop.DBus",
                    member="ListNames",
                )
            )

            if reply.message_type == MessageType.ERROR:
                raise Exception(reply.body[0])

            print(json.dumps(reply.body[0], indent=2))


        asyncio.run(main())
    """)


@importorskip('patoolib')
def test_patoolib(pyi_builder):
    pyi_builder.test_source("""
        import patoolib

        archive = 'archive.zip'

        # The call to `get_archive_cmdlist_func` triggers import of module from `patoolib.programs` via
        # `importlib.import_module`; the set up below is based on code from `patoolib._extract_archive`.
        archive_format, compression = patoolib.get_archive_format(archive)
        print(f"Archive format: {archive_format}")
        print(f"Compression: compression")

        program = patoolib.find_archive_program(archive_format, 'extract')
        print(f"Program: {program}")

        cmdlist = patoolib.get_archive_cmdlist_func(program, 'extract', archive_format)
        print(f"Cmdlist: {cmdlist}")
    """)


@importorskip('cmocean')
def test_cmocean(pyi_builder):
    pyi_builder.test_source("""
        import cmocean
    """)


@importorskip('tzwhere')
def test_tzwhere(pyi_builder):
    pyi_builder.test_source("""
        from tzwhere import tzwhere
        tzwhere.tzwhere()
    """)


@importorskip('pydicom')
def test_pydicom(pyi_builder):
    pyi_builder.test_source("""
        import pydicom
    """)


@importorskip('pyexcel_ods')
def test_pyexcel_ods(pyi_builder):
    pyi_builder.test_source("""
        import pyexcel_ods
    """)


@importorskip('itk')
def test_itk(pyi_builder):
    pyi_builder.test_source("""
        import itk
    """)


@importorskip('slixmpp')
def test_slixmpp(pyi_builder):
    pyi_builder.test_source("""
        import slixmpp
        slixmpp.ClientXMPP('username', 'password')
    """)


@importorskip('capstone')
def test_capstone(pyi_builder):
    pyi_builder.test_source("""
        import capstone
        capstone.__version__
    """)


@importorskip('yapf')
def test_yapf(pyi_builder):
    pyi_builder.test_source("""
        import yapf
    """)


@importorskip('grapheme')
def test_grapheme(pyi_builder):
    pyi_builder.test_source("""
        import grapheme
    """)


@importorskip('xmlschema')
def test_xmlschema(pyi_builder):
    pyi_builder.test_source("""
        import xmlschema
    """)


@importorskip('saml2')
def test_saml2(pyi_builder):
    pyi_builder.test_source("""
        # this loads XSD files
        import saml2.xml.schema

        # this loads submodules from saml2.attributemap
        from saml2.attribute_converter import ac_factory
        ac_factory()
    """)


# The prerequisite for this test is that tkinter can be used unfrozen, so try instantiating a window in a subprocess
# to verify that this is the case. This check should cover the following scenarios:
#  - tkinter missing
#  - import of tkinter crashes python interpreter
#  - tkinter.Tk() fails due to DISPLAY not being set on linux
#  - tkinter.Tk() fails due to faulty build (e.g., due to Tcl/Tk version mix-up, as seen with python <= 3.10 builds on
#    macos-12 GHA runners; https://github.com/actions/setup-python/issues/649#issuecomment-1745056485)
def _tkinter_fully_usable():
    from PyInstaller import isolated

    @isolated.decorate
    def _create_tkinter_window():
        import tkinter
        tkinter.Tk()

    try:
        _create_tkinter_window()
    except Exception:
        return False

    return True


@importorskip('sv_ttk')
def test_sv_ttk(pyi_builder):
    if not _tkinter_fully_usable():
        pytest.skip("tkinter is not fully usable.")
    pyi_builder.test_source("""
        import sv_ttk

        # Initialize sv_ttk to ensure it works correctly
        sv_ttk.set_theme("dark")
    """)


@importorskip('tkinterdnd2')
def test_tkinterdnd2(pyi_builder):
    if not _tkinter_fully_usable():
        pytest.skip("tkinter is not fully usable.")
    pyi_builder.test_source("""
        import tkinter
        import tkinterdnd2

        root = tkinterdnd2.TkinterDnD.Tk()

        list_box = tkinter.Listbox(root)
        list_box.insert(1, "drag files here")

        list_box.drop_target_register(tkinterdnd2.DND_FILES)
        list_box.dnd_bind('<<Drop>>', lambda e: list_box.insert(tkinter.END, e.data))

        list_box.pack()

        def shutdown_timer_callback():
            print("Shutting down!")
            root.destroy()

        shutdown_interval = 1000  # ms
        print(f"Starting shutdown timer ({shutdown_interval} ms)...")
        root.after(shutdown_interval, shutdown_timer_callback)

        print("Entering main loop...")
        root.mainloop()

        print("Done!")
    """)


@importorskip('toga')
def test_toga(pyi_builder):
    pyi_builder.test_script(
        "pyi_toga_app.py",
        app_args=['--automatic-shutdown', '5'],
        pyi_args=['--windowed'] if is_darwin else [],
    )


@importorskip('numbers_parser')
def test_numbers_parser(pyi_builder, tmp_path):
    output_filename = tmp_path / "output.numbers"
    pyi_builder.test_source("""
        import sys
        import numbers_parser

        output_filename = sys.argv[1]

        doc = numbers_parser.Document()
        doc.add_sheet("New Sheet", "New Table")
        sheet = doc.sheets["New Sheet"]
        table = sheet.tables["New Table"]
        table.write(1, 1, 1000)
        table.write(1, 2, 2000)
        table.write(1, 3, 3000)
        doc.save(output_filename)
    """, app_args=[str(output_filename)])


@importorskip('fsspec')
def test_fsspec_protocols(pyi_builder, tmp_path):
    # Get the list of working protocols in unfrozen python
    @isolated.decorate
    def _get_working_fsspec_protocols():
        import fsspec

        working_protocols = []
        for protocol in fsspec.available_protocols():
            try:
                fsspec.get_filesystem_class(protocol)
                working_protocols.append(protocol)
            except ImportError:
                pass
            except Exception:
                # Work around for fsspec/filesystem_spec#1805
                pass

        return sorted(working_protocols)

    protocols_unfrozen = _get_working_fsspec_protocols()
    print(f"Unfrozen protocols: {protocols_unfrozen}")

    assert protocols_unfrozen, "No working protocols found!"

    # Obtain list of working protocols in frozen application.
    output_file = tmp_path / "output.txt"

    pyi_builder.test_source("""
        import sys
        import fsspec

        working_protocols = []
        for protocol in fsspec.available_protocols():
            try:
                obj = fsspec.get_filesystem_class(protocol)
                working_protocols.append(protocol)
            except ImportError:
                pass
            except Exception:
                # Work-around for fsspec/filesystem_spec#1805
                pass

        with open(sys.argv[1], 'w') as fp:
            for protocol in working_protocols:
                print(f"{protocol}", file=fp)
    """, app_args=[str(output_file)])

    with open(output_file, "r") as fp:
        protocols_frozen = sorted(line.strip() for line in fp)
    print(f"Frozen protocols: {protocols_frozen}")

    assert protocols_frozen == protocols_unfrozen


@importorskip('zarr')
@importorskip('xarray')
def test_xarray_to_zarr(pyi_builder):
    pyi_builder.test_source("""
        import xarray as xr
        import numpy as np

        data = xr.DataArray(
            np.random.randn(2, 3),
            dims=("x", "y"),
            coords={"x": [10, 20]},
        )
        data_zarr = data.to_zarr()
        print(data)
    """)


@importorskip('intake')
def test_intake(pyi_builder):
    pyi_builder.test_source("""
        import intake

        print(f"intake version: {intake.__version__}")
        catalog = intake.Catalog()
    """)


@importorskip('intake')
def test_intake_plugins(pyi_builder, tmp_path):
    # Get the list of plugins in unfrozen python
    @isolated.decorate
    def _get_intake_plugins():
        import intake
        return sorted(list(intake.registry))

    plugins_unfrozen = _get_intake_plugins()
    print(f"Unfrozen plugins: {plugins_unfrozen}")

    # Obtain list of plugins in frozen application.
    output_file = tmp_path / "output.txt"

    pyi_builder.test_source("""
        import sys
        import intake

        with open(sys.argv[1], 'w') as fp:
            for plugin in intake.registry:
                print(f"{plugin}", file=fp)
    """, app_args=[str(output_file)])

    with open(output_file, "r") as fp:
        plugins_frozen = sorted(line.strip() for line in fp)
    print(f"Frozen plugins: {plugins_frozen}")

    assert plugins_frozen == plugins_unfrozen


@importorskip('h3')
def test_h3(pyi_builder):
    pyi_builder.test_source("""
        import h3
    """)


@importorskip('selectolax')
def test_selectolax(pyi_builder):
    pyi_builder.test_source("""
        import selectolax
    """)


@importorskip('ruamel.yaml')
@pytest.mark.skipif(
    not is_module_satisfies('ruamel.yaml.string'),
    reason='ruamel.yaml.string plugin is not installed',
)
def test_ruamel_yaml_string_plugin(pyi_builder):
    pyi_builder.test_source("""
        import ruamel.yaml

        yaml = ruamel.yaml.YAML(typ=['rt', 'string'])
        data  = dict(abc=42, help=['on', 'its', 'way'])
        print(yaml.dump_to_string(data))
    """)


@importorskip('pypdfium2')
def test_pypdfium2(pyi_builder):
    pyi_builder.test_source("""
        import pypdfium2
    """)


# python-dateutil 3.0.0 deprecated dateutil.zoneinfo and removed the package-provided timezone info file.
@importorskip('dateutil')
@pytest.mark.skipif(is_module_satisfies('python-dateutil >= 3.0.0'),
                    reason='This test is not applicable to python-dateutil >= 3.0.0')
def test_dateutil_zoneinfo(pyi_builder):
    pyi_builder.test_source("""
        from dateutil.zoneinfo import getzoneinfofile_stream

        assert getzoneinfofile_stream()
    """)


@importorskip('dateutil')
def test_dateutil(pyi_builder):
    pyi_builder.test_source("""
        import sys

        import dateutil.parser
        import dateutil.rrule
        import dateutil.relativedelta

        reference_datetime = dateutil.parser.parse("Sat Oct 11 17:13:46 UTC 2003")
        reference_date = reference_datetime.date()

        print(f"Reference date: {reference_date}", file=sys.stderr)

        year = dateutil.rrule.rrule(
            dateutil.rrule.YEARLY,
            dtstart=reference_datetime,
            bymonth=8,
            bymonthday=13,
            byweekday=dateutil.rrule.FR,
        )[0].year

        print(f"Year with next Aug 13th on a Friday is: {year}", file=sys.stderr)

        rdelta = dateutil.relativedelta.relativedelta(
            dateutil.easter.easter(year),
            reference_date,
        )

        print(f"How far is the Easter of that year: {rdelta}", file=sys.stderr)
        print(f"And the Easter of that year is: {reference_date + rdelta}", file=sys.stderr)
    """)


@importorskip('niquests')
def test_niquests(pyi_builder):
    pyi_builder.test_source("""
        import niquests

        try:
            with niquests.Session() as s:
                s.get("http://tarpit/timeout", timeout=0.001)
        except (niquests.ConnectionError, niquests.Timeout):
            pass

        try:
            with niquests.Session(disable_http1=True) as s:
                s.get("http://tarpit/timeout", timeout=0.001)
        except (niquests.ConnectionError, niquests.Timeout):
            pass

        try:
            with niquests.Session(disable_http1=True, disable_http2=True) as s:
                s.get("https://tarpit/timeout", timeout=0.001)
        except (niquests.ConnectionError, niquests.Timeout):
            pass

        try:
            with niquests.Session() as s:
                s.get("sse://tarpit/timeout", timeout=0.001)
        except (niquests.ConnectionError, niquests.Timeout):
            pass
    """)


@importorskip('emoji')
def test_emoji(pyi_builder):
    pyi_builder.test_source("""
        import emoji
    """)


# Basic test for urllib3 - either from urllib3 or urllib3-future
@importorskip('urllib3')
def test_urllib3(pyi_builder):
    pyi_builder.test_source("""
        import urllib3

        http = urllib3.PoolManager()
        try:
            resp = http.request("GET", "https://localhost/robots.txt")
        except urllib3.exceptions.HTTPError:
            pass
    """)


# Basic test for urllib3_future from urllib3-future
@importorskip('urllib3_future')
def test_urllib3_future(pyi_builder):
    pyi_builder.test_source("""
        import urllib3_future

        http = urllib3_future.PoolManager()
        try:
            resp = http.request("GET", "https://localhost/robots.txt")
        except urllib3_future.exceptions.HTTPError:
            pass
    """)


@importorskip('black')
def test_black(pyi_builder):
    pyi_builder.test_source("""
        import black

        mode = black.Mode(
            target_versions=set(),  # auto-detect
            line_length=120,
        )

        code = "print ('hello, world') "
        print("Original code: {code!r}")

        reformatted_code = black.format_file_contents(
            code,
            fast=False,
            mode=mode,
        )
        print("Reformatted code: {code!r}")

        # Try reformatting again - this should raise black.NothingChanged
        try:
            reformatted_code2 = black.format_file_contents(
                reformatted_code,
                fast=False,
                mode=mode,
            )
        except black.NothingChanged:
            pass
        else:
            raise RuntimeError("black.NothingChanged exception was not raised!")
    """)


@importorskip('blib2to3')
def test_black_blib2to3_pygram(pyi_builder):
    pyi_builder.test_source("""
        import blib2to3.pygram
    """)


@importorskip('blib2to3')
def test_black_blib2to3_pytree(pyi_builder):
    pyi_builder.test_source("""
        import blib2to3.pytree
    """)


@importorskip('frictionless')
def test_frictionless(pyi_builder, tmp_path):
    # Example CSV file, taken from upstream example at
    # https://framework.frictionlessdata.io/docs/getting-started.html
    csv_file = tmp_path / "example.csv"
    csv_file.write_text("\n".join([
        "id,name,,name"
        "1,english"
        "1,english"
        ""
        "2,german,1,2,3"
    ]))

    pyi_builder.test_source("""
        import sys
        import pprint

        import frictionless

        filename = sys.argv[1]

        # frictionless.describe()
        print("Testing frictionless.describe...")
        output = frictionless.describe(filename)
        pprint.pprint(output)

        # frictionless.extract()
        print("Testing frictionless.extract...")
        output = frictionless.extract(filename)
        pprint.pprint(output)

        # frictionless.validate()
        print("Testing frictionless.validate...")
        output = frictionless.validate(filename)
        pprint.pprint(output)
    """, app_args=[str(csv_file)])


@importorskip('pandas')
@importorskip('pandera')
def test_pandera(pyi_builder):
    # Example from pandera's Quick Start
    pyi_builder.test_source("""
        import pandas as pd
        import pandera as pa

        # data to validate
        df = pd.DataFrame({
            "column1": [1, 4, 0, 10, 9],
            "column2": [-1.3, -1.4, -2.9, -10.1, -20.4],
            "column3": ["value_1", "value_2", "value_3", "value_2", "value_1"]
        })

        # define schema
        schema = pa.DataFrameSchema({
            "column1": pa.Column(int, checks=pa.Check.le(10)),
            "column2": pa.Column(float, checks=pa.Check.lt(-1.2)),
            "column3": pa.Column(str, checks=[
                pa.Check.str_startswith("value_"),
                # define custom checks as functions that take a series as input and
                # outputs a boolean or boolean Series
                pa.Check(lambda s: s.str.split("_", expand=True).shape[1] == 2)
            ]),
        })

        validated_df = schema(df)
        print(validated_df)
    """)


@importorskip('tkinterweb')
def test_tkinterweb(pyi_builder):
    if not _tkinter_fully_usable():
        pytest.skip("tkinter is not fully usable.")

    # NOTE: run_from_path=True prevents `pyi_builder` from completely clearing the `PATH` environment variable. At the
    # time of writing, `tkinterweb_tkhtml` v1.1.2 raises error if `PATH` is missing from `os.environ`.
    pyi_builder.test_source("""
        import tkinter
        import tkinterweb

        root = tkinter.Tk()
        frame = tkinterweb.HtmlFrame(root, messages_enabled=False)

        # Load a test string that uses all files that should have been bundled
        frame.load_html(
            "<img src='this path doesn't exist' alt='Hello, World!'/>"
            "<p>Hello Again!</p>"
            "<select><option>Hi...</option></select>"
        )
    """, run_from_path=True)


@importorskip('tkinterweb_tkhtml')
def test_tkinterweb_tkhtml(pyi_builder):
    if not _tkinter_fully_usable():
        pytest.skip("tkinter is not fully usable.")

    # See comment in `test_tkinterweb` as to why `run_from_path=True` is required.
    pyi_builder.test_source("""
        import tkinter
        import tkinterweb_tkhtml

        root = tkinter.Tk()

        tkhtml_file, tkhtml_version, experimental = tkinterweb_tkhtml.get_tkhtml_file(None, experimental=False)
        print(f"Loading tkhtml version {tkhtml_version!r}: {tkhtml_file!r}")
        tkinterweb_tkhtml.load_tkhtml_file(root, tkhtml_file)

        frame = tkinter.Widget(root, "html")

        # Load a test string
        frame.tk.call(frame._w, "parse", "<p>Hello, World!</p>")
    """, run_from_path=True)


@importorskip('tkinterweb_tkhtml')
@importorskip('tkinterweb_tkhtml_extras')
def test_tkinterweb_tkhtml_extras(pyi_builder):
    # See comment in `test_tkinterweb` as to why `run_from_path=True` is required.
    pyi_builder.test_source("""
        import pathlib

        import tkinterweb_tkhtml
        import tkinterweb_tkhtml_extras

        # Print all available tkhtml binaries
        print("Available tkhtml binaries:", tkinterweb_tkhtml.ALL_TKHTML_BINARIES)

        # Check that at least one binary is available in base and extras package, respectively.
        base_path = pathlib.Path(tkinterweb_tkhtml.__file__).parent
        extras_path = pathlib.Path(tkinterweb_tkhtml_extras.__file__).parent

        found_base = False
        found_extras = False

        for path, name in tkinterweb_tkhtml.ALL_TKHTML_BINARIES:
            path = pathlib.Path(path)
            if base_path in path.parents or base_path == path:
                print(f"Found binary in tkinterweb_tkhtml package: {name!r} in {str(path)!r}")
                found_base = True
            if extras_path in path.parents or base_path == path:
                print(f"Found binary in tkinterweb_tkhtml_extras package: {name!r} in {str(path)!r}")
                found_extras = True

        assert found_base, "Did not find binary in tkinterweb_tkhtml package!"
        assert extras_path, "Did not find binary in tkinterweb_tkhtml_extras package!"
    """, run_from_path=True)


@importorskip('narwhals')
def test_narwhals(pyi_builder):
    pyi_builder.test_source("""
        import narwhals
    """)


@importorskip('pynng')
def test_pynng(pyi_builder):
    pyi_builder.test_source("""
        import pynng
    """)


@importorskip('uuid6')
def test_uuid6(pyi_builder):
    pyi_builder.test_source("""
        import uuid6

        my_uuid = uuid6.uuid6()
        print(my_uuid)
        assert my_uuid < uuid6.uuid6()
    """)


@importorskip("globus_sdk")
def test_globus_sdk(pyi_builder):
    pyi_builder.test_source("""
        from globus_sdk import (
            ClientCredentialsAuthorizer,
            ConfidentialAppAuthClient,
            IterableTransferResponse,
            TransferAPIError,
            TransferClient,
            TransferData,
        )
    """)


@importorskip('duckdb')
def test_duckdb(pyi_builder):
    pyi_builder.test_source("""
        import duckdb

        # NOTE: do not try to show the results via `.show()` method
        # or using `print()`, as it uses characters that are incompatible
        # with encoding used on Windows for redirected stdout/stderr!
        r1 = duckdb.sql("SELECT 42 AS i")
        print(f"r1: {r1.fetchall()}")

        r2 = duckdb.sql("SELECT i * 2 AS k FROM r1")
        print(f"r2: {r2.fetchall()}")
    """)


@importorskip('duckdb')
@importorskip('fsspec')
def test_duckdb_read_json(pyi_builder):
    pyi_builder.test_source("""
        import io

        import duckdb

        json_data = '''
            [
              {
                "id": 1,
                "title": "Entry #1",
              },
              {
                "id": 2,
                "title": "Entry #2",
              },
              {
                "id": 3,
                "title": "Entry #3",
              }
            ]
        '''

        data = duckdb.read_json(io.StringIO(json_data))
        print(f"Records: {data.fetchall()}")
    """)


@importorskip('dateparser')
def test_dateparser(pyi_builder):
    pyi_builder.test_source("""
        import datetime
        import os
        import sys

        import dateparser

        # The test tries to print the date strings it is testing, and some of them contain Unicode characters. On
        # Windows, when stdout is redirected (for example, by pytest to capture the output), stdout is configured
        # to use system locale encoding. So for this to work, we need to force it into utf-8 mode.
        if os.name == "nt" and sys.stdout.encoding != "utf-8":
            sys.stdout.reconfigure(encoding="utf-8")

        # Couple of examples from dateparser's "Basic Usage"
        test_cases = (
            ('12/12/12', datetime.datetime(2012, 12, 12, 0, 0)),
            ('Fri, 12 Dec 2014 10:55:50', datetime.datetime(2014, 12, 12, 10, 55, 50)),
            # Spanish (Tuesday 21 October 2014)
            ('Martes 21 de Octubre de 2014', datetime.datetime(2014, 10, 21, 0, 0)),
            # French (11 December 2014 at 09:00)
            ('Le 11 Décembre 2014 à 09:00', datetime.datetime(2014, 12, 11, 9, 0)),
            # Russian (13 January 2015 at 13:34)
            ('13 января 2015 г. в 13:34', datetime.datetime(2015, 1, 13, 13, 34)),
            # Thai (1 October 2005, 1:00 AM)
            ('1 เดือนตุลาคม 2005, 1:00 AM', datetime.datetime(2005, 10, 1, 1, 0))
        )

        for date_string, expected_result in test_cases:
            print(f"Parsing string: {date_string!r}")
            print(f"Expected: {expected_result}")
            dt = dateparser.parse(date_string)
            print(f"Result:   {dt}")

            assert dt == expected_result
            print("")
    """)


@requires("nicegui >= 3.0")
def test_nicegui(pyi_builder):
    pyi_builder.test_source("""
        import asyncio
        import multiprocessing
        import os
        from contextlib import asynccontextmanager

        import httpx
        from nicegui import core, ui
        from nicegui.functions.download import download
        from nicegui.functions.navigate import Navigate
        from nicegui.functions.notify import notify
        from nicegui.testing.user_plugin import User


        async def test_button_click():
            @asynccontextmanager
            async def user_of(ui_code):
                try:
                    # simulate user and keep NiceGUI fully headless for tests
                    os.environ['NICEGUI_USER_SIMULATION'] = 'true'

                    # don't spawn reloader/native window; don't open browser
                    ui.run(ui_code, reload=False, native=False, show=False)

                    async with core.app.router.lifespan_context(core.app):
                        async with httpx.AsyncClient(
                            transport=httpx.ASGITransport(core.app),
                            base_url='http://test'
                        ) as client:
                            yield User(client)
                finally:
                    os.environ.pop('NICEGUI_USER_SIMULATION', None)
                    ui.navigate = Navigate()
                    ui.notify = notify
                    ui.download = download

            def ui_code() -> None:
                ui.button('Click me', on_click=lambda: ui.notify('Hello World!'))

            async with user_of(ui_code) as user:
                await user.open('/')
                await user.should_see('Click me')
                user.find(ui.button).click()
                await user.should_see('Hello World!')


        if __name__ == '__main__':
            multiprocessing.freeze_support()  # important for PyInstaller on Windows
            asyncio.run(test_button_click())
            print('Test passed.')
    """)


@importorskip("pyecharts")
def test_pyecharts(pyi_builder):
    pyi_builder.test_source("""
        import pyecharts

        assert pyecharts.__version__ is not None
        bar = pyecharts.charts.Bar()
        bar.add_xaxis(["shirts", "cardigans", "chiffons", "trousers", "heels", "socks"])
        bar.add_yaxis("Merchant A", [5, 20, 36, 10, 75, 90])
        html = bar.render_embed()
        assert "Merchant A" in html
    """)


@importorskip("pymeshlab")
def test_pymeshlab(pyi_builder, tmp_path):
    pyi_builder.test_source(
        """
        import sys
        import pymeshlab

        ms = pymeshlab.MeshSet()
        ms.create_noisy_isosurface(resolution=16)
        ms.save_current_mesh(sys.argv[1])
        """,
        # macOS wheel for pymeshlab includes a .framework bundle, so build and test an .app bundle as well, to check for
        # codesign compliance.
        pyi_args=['--windowed'] if is_darwin else [],
        app_args=[str(tmp_path / 'output.ply')],
    )


@importorskip("fake_useragent")
def test_fakeuseragent(pyi_builder):
    pyi_builder.test_source("""
        import fake_useragent

        ua = fake_useragent.UserAgent()
        print(ua.random)
    """)


@importorskip("ddgs")
def test_ddgs(pyi_builder):
    pyi_builder.test_source("""
        import ddgs

        results = ddgs.DDGS().text("PyInstaller", max_results=5)

        # NOTE: do not try to print the results, as they may contain
        # characters that are incompatible with encoding used on Windows
        # for redirected stdout/stderr!
        #for result in results:
        #    print(result)
    """)


@importorskip("pytokens")
def test_pytokens(pyi_builder):
    pyi_builder.test_source("""
        import pytokens
    """)


@importorskip("adbc_driver_manager")
def test_adbc_driver_manager_sdk(pyi_builder):
    pyi_builder.test_source("""
        import adbc_driver_manager
    """)


@importorskip("rich")
def test_rich_print(pyi_builder, tmp_path):
    pyi_builder.test_source(
        """
        import sys
        import rich.console

        # Instead of letting Console write to stdout/stderr, force redirection to a file. Otherwise, the test fails on
        # Windows, where pytest's redirect of stdout/stderr for capture purposes causes the streams to use local
        # encoding instead of UTF-8.
        output_file = sys.argv[1]
        with open(output_file, 'w', encoding='utf8') as fp:
            console = rich.console.Console(file=fp)
            console.print(":green_circle:")
        """,
        app_args=[str(tmp_path / 'output.txt')],
    )


@importorskip("chardet")
def test_chardet(pyi_builder, tmp_path):
    # Test string from:  https://chardet.readthedocs.io/en/7.0.1/usage.html#basic-detection
    # The output of earlier versions of chardet (i.e., 5.2.0 that Debian and Fedora are packaging at the time of
    # writing) does not match that of later versions. Therefore, we compare output of frozen test application to output
    # of unfrozen chardet, rather than against fixed expected output.
    import json

    test_string = "München ist die Hauptstadt Bayerns und eine der schönsten Städte Deutschlands."
    test_encoding = "windows-1252"

    output_file = tmp_path / "output.json"

    pyi_builder.test_source(f"""
        import sys
        import json

        import chardet

        # https://chardet.readthedocs.io/en/7.0.1/usage.html#basic-detection
        result = chardet.detect(
            {test_string!r}.encode({test_encoding!r})
        )
        print(result)

        with open(sys.argv[1], 'w', encoding='utf-8') as fp:
            json.dump(result, fp)
    """, app_args=[str(output_file)])

    with open(output_file, "r", encoding="utf-8") as fp:
        frozen_output = json.load(fp)

    # Get unfrozen (reference) output
    @isolated.decorate
    def _get_unfrozen_output(test_string, test_encoding):
        import json
        import chardet
        result = chardet.detect(test_string.encode(test_encoding))
        return json.dumps(result)

    unfrozen_output = json.loads(_get_unfrozen_output(test_string, test_encoding))

    print(f"Frozen output: {frozen_output}")
    print(f"Unfrozen output: {unfrozen_output}")

    assert frozen_output == unfrozen_output


@importorskip("imagingcontrol4")
def test_imagingcontrol4(pyi_builder):
    pyi_builder.test_source("""
        from imagingcontrol4.library import Library

        # Will cause the library to load the dynamic libraries (and fail if they are not present)
        Library.init()
""")


# Run this test only in onedir mode; both to avoid running out of space on the CI runner (tesnorrt 11.0.0.114
# installation in a clean virtual environment takes 4.3 GB; a onedir build is 4.3 GB as well; onefile build
# has 3.5 GB PKG in build directory , and 3.5 GB executable in dist directory) and also because onefile build
# is pushing close to the 4 GB limit size on PyInstaller executables...
@importorskip("tensorrt")
@pytest.mark.parametrize('pyi_builder', ['onedir'], indirect=True)
def test_tensorrt(pyi_builder):
    pyi_builder.test_source("""
        import tensorrt as trt

        # Force TensorRT to load its shared libraries (and fail if they are not present).
        logger = trt.Logger(trt.Logger.WARNING)
        trt.init_libnvinfer_plugins(logger, "")
""")


@importorskip("plum")
def test_plum(pyi_builder):
    pyi_builder.test_source("""
        from datetime import timedelta
        from plum import dispatch

        class Serializer:
            @dispatch
            def serialize(self, value: timedelta) -> str:
                return str(value)

        s = Serializer()
        assert s.serialize(timedelta(seconds=90)) == "0:01:30"
""")


@importorskip("procrastinate")
def test_procrastinate(pyi_builder):
    pyi_builder.test_source("""
        import procrastinate
        from procrastinate.schema import SchemaManager

        # procrastinate.metadata reads the distribution metadata when the top-level package is imported.
        assert procrastinate.__version__

        # procrastinate.sql parses sql/queries.sql when it is imported.
        assert 'defer_jobs' in procrastinate.sql.queries

        # sql/schema.sql is read on demand.
        assert 'CREATE TABLE' in SchemaManager.get_schema()
""")


@importorskip("py_ecc")
def test_py_ecc(pyi_builder):
    pyi_builder.test_source("""
        from py_ecc.bls import G2ProofOfPossession as bls_pop

        private_key = 5566
        public_key = bls_pop.SkToPk(private_key)

        message = b'Message to be signed'

        # Signing
        signature = bls_pop.Sign(private_key, message)

        # Verifying
        assert bls_pop.Verify(public_key, message, signature)
""")


@importorskip("dogpile.cache")
def test_dogpile_cache(pyi_builder):
    pyi_builder.test_source("""
        from dogpile.cache import make_region
        from dogpile.cache.api import NO_VALUE

        # Resolve backends by their registered names, as applications do.
        region = make_region().configure('dogpile.cache.null')
        region.set('key', 'value')
        assert region.get('key') is NO_VALUE

        for backend in ('dogpile.cache.memory', 'dogpile.cache.memory_pickle'):
            region = make_region().configure(backend)
            region.set('key', {'value': 42})
            assert region.get('key') == {'value': 42}
""")


@importorskip("pymupdf")
def test_pymupdf(pyi_builder, tmp_path):
    pdf_filename = tmp_path / 'output.pdf'
    txt_filename = tmp_path / 'output.txt'

    pyi_builder.test_source("""
        # Based on examples at https://pymupdf.readthedocs.io/en/latest/the-basics.html
        import sys

        import pymupdf

        pdf_filename = sys.argv[1]
        txt_filename = sys.argv[2]

        # Create new document and add a page with text
        doc = pymupdf.open()
        n = doc.insert_page(
            -1,  # default insertion point
            text="The quick brown fox jumped over the lazy dog",
            fontsize=11,
            width=595,
            height=842,
            fontname="Helvetica",  # default font
            fontfile=None,  # any font file name
            color=(0, 0, 0),  # text color (RGB)
        )
        doc.save(pdf_filename)

        # Re-open the generated document and extract the text
        doc = pymupdf.open(pdf_filename)
        with open(txt_filename, "w") as fp:
            for page in doc:
                text = page.get_text()
                fp.write(text)
        doc.close()
    """, app_args=[str(pdf_filename), str(txt_filename)])

    text = txt_filename.read_text(encoding='utf-8').strip()
    assert text == 'The quick brown fox jumped over the lazy dog'


@importorskip("openstack")
def test_openstacksdk(pyi_builder):
    pyi_builder.test_source("""
        # openstack/version.py reads the openstacksdk distribution metadata via pbr
        # when it is imported.
        from openstack import version
        assert version.__version__

        # openstack/config reads its defaults.json from the package directory.
        from openstack.config import defaults
        assert 'auth_type' in defaults.get_defaults()

        # Vendor profiles are JSON and YAML files in config/vendors/, globbed
        # at run-time; a missing profile is silently ignored.
        from openstack.config import vendors
        assert vendors.get_profile('ovh')
        assert vendors.get_profile('limestonenetworks')

        # Service proxies live in per-service sub-packages that are resolved by
        # service type and microversion at run-time.
        from openstack.block_storage.v3 import _proxy
        assert _proxy.Proxy
""")


@importorskip("keystoneauth1")
def test_keystoneauth1(pyi_builder):
    pyi_builder.test_source("""
        # Auth plugins are loaded through stevedore, from the keystoneauth1.plugin
        # entry-point namespace, so the distribution metadata is required.
        from keystoneauth1 import loading
        assert loading.get_plugin_loader('password')
        assert loading.get_plugin_loader('v3token')
""")


@importorskip("os_service_types")
def test_os_service_types(pyi_builder):
    pyi_builder.test_source("""
        import os_service_types

        # os_service_types/__init__.py reads the distribution metadata via pbr.
        assert os_service_types.__version__

        # The service-type authority is shipped as a JSON data file.
        service_types = os_service_types.ServiceTypes()
        assert service_types.get_service_type('compute') == 'compute'
""")


@importorskip("marimo")
def test_marimo_markdown(pyi_builder):
    pyi_builder.test_source("""
        import marimo as mo

        # marimo passes pymdownx extensions to markdown by name, so they are
        # imported dynamically.
        html = mo.md("```python\\nx = 1\\n```\\n\\n- [x] done").text
        assert 'codehilite' in html
        assert 'task-list' in html
""")


@importorskip("marimo")
def test_marimo_asgi_app(pyi_builder, tmp_path):
    notebook_file = tmp_path / "notebook.py"
    notebook_file.write_text(
        "import marimo\n"
        "app = marimo.App()\n"
        "\n"
        "@app.cell\n"
        "def _():\n"
        "    return\n"
    )

    pyi_builder.test_source("""
        import socket
        import sys
        import threading
        import time
        import urllib.error
        import urllib.request

        import marimo
        import uvicorn

        notebook_file = sys.argv[1]

        # Serving a notebook requires the frontend files from marimo/_static.
        app = marimo.create_asgi_app().with_app(path="", root=notebook_file).build()

        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]

        server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning"))
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()

        try:
            for _ in range(100):
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as response:
                        assert response.status == 200
                        assert b"<html" in response.read().lower()
                    break
                except urllib.error.HTTPError:
                    raise
                except urllib.error.URLError:
                    time.sleep(0.1)
            else:
                raise RuntimeError("Server did not start!")
        finally:
            server.should_exit = True
            thread.join(timeout=10)
    """, app_args=[str(notebook_file)])


@importorskip("magika")
def test_magika(pyi_builder):
    pyi_builder.test_source("""
        from magika import Magika

        # Magika loads its ONNX model and configuration from package data files.
        code = (
            b"import os\\n\\n\\n"
            b"def main():\\n    for name in os.listdir('.'):\\n        print(name)\\n\\n\\n"
            b"main()\\n"
        )
        result = Magika().identify_bytes(code)
        assert result.ok
        assert str(result.output.label) == 'python', result.output.label
""")


@importorskip("litellm")
def test_litellm(pyi_builder):
    pyi_builder.test_source("""
        import litellm

        # Model information comes from the bundled model cost map (a JSON data file).
        assert litellm.get_max_tokens("gpt-4o") > 0
""")


@importorskip("pyfiglet")
def test_pyfiglet(pyi_builder):
    pyi_builder.test_source("""
        import pyfiglet

        # Fonts are data files in the `pyfiglet/fonts` directory, loaded via `importlib.resources`.
        assert pyfiglet.figlet_format("Hi", font="slant").strip()
        assert "standard" in pyfiglet.FigletFont.getFonts()
""")


@importorskip("xnat")
def test_xnat(pyi_builder):
    pyi_builder.test_source("""
        # Importing `xnat` imports `xnat.convert_xsd`, which reads the source of `xnat/header.py` at import time.
        import xnat
""")


@importorskip("pyvis")
def test_pyvis(pyi_builder, tmp_path):
    # Current version of pyvis attempts to create HTML file without specifying the encoding, which fails on
    # Windows with: `'charmap' codec can't encode characters in position 263607-263621: character maps to <undefined>`.
    # https://github.com/WestHealth/pyvis/blob/v0.3.2/pyvis/network.py#L526
    # https://github.com/WestHealth/pyvis/blob/v0.3.2/pyvis/network.py#L529
    # As a work-around, force UTF-8 mode in the test program.
    pyi_args = ['--python-option', 'X utf8=1'] if is_win else []

    pyi_builder.test_source("""
        import os
        import sys

        from pyvis.network import Network

        # The HTML templates are loaded from `pyvis/templates`; with `cdn_resources='local'`, the JavaScript/CSS
        # resources are copied from `pyvis/templates/lib` into the `lib` directory next to the output file.
        for cdn_resources in ['remote', 'local', 'in_line']:
            output_dir = os.path.join(sys.argv[1], cdn_resources)
            os.makedirs(output_dir)
            os.chdir(output_dir)

            network = Network(cdn_resources=cdn_resources)
            network.add_node(1, label="a")
            network.add_node(2, label="b")
            network.add_edge(1, 2)
            network.write_html("graph.html", notebook=False)

            assert os.path.getsize("graph.html") > 0
            if cdn_resources == 'local':
                assert os.listdir("lib")
    """, pyi_args=pyi_args, app_args=[str(tmp_path)])


@importorskip("libsvm")
def test_libsvm(pyi_builder):
    pyi_builder.test_source("""
        from libsvm.svmutil import svm_parameter, svm_predict, svm_problem, svm_train

        # The shared library `libsvm/clib.<python-tag>.<ext>` is loaded via `ctypes.CDLL` when `libsvm.svm` is imported.
        y = [1, -1, 1, -1]
        x = [{1: 1, 2: 1}, {1: -1, 2: -1}, {1: 2, 2: 1}, {1: -2, 2: -1}]
        model = svm_train(svm_problem(y, x), svm_parameter('-q'))
        labels, _, _ = svm_predict(y, x, model, '-q')
        assert labels == y
""")


@importorskip("holidays")
def test_holidays(pyi_builder):
    pyi_builder.test_source("""
        import holidays

        # Holiday name translations are `.mo` files in the `holidays/locale` directory, loaded via `gettext`.
        kr_holidays = holidays.country_holidays('KR', years=2026, language='en_US')
        assert kr_holidays['2026-03-01'] == 'Independence Movement Day'
        assert holidays.DE(years=2026, language='en_US')['2026-12-25'] == 'Christmas Day'
""")


@importorskip("dipy")
def test_dipy(pyi_builder):
    pyi_builder.test_source("""
        # Reads sphere definitions from dipy/data/files at import time.
        from dipy.data import get_sphere

        assert get_sphere(name='repulsion100').vertices.shape == (100, 3)
    """)


@importorskip("netaddr")
def test_netaddr(pyi_builder):
    pyi_builder.test_source("""
        import netaddr

        # Reads netaddr/eui/oui.idx and netaddr/eui/oui.txt
        assert netaddr.EUI('00-1B-77-49-54-FD').oui.registration().org == 'Intel Corporate'

        # Reads the .xml files in netaddr/ip
        assert netaddr.IPAddress('224.0.0.1').info['Multicast']
    """)


@importorskip("cron_descriptor")
def test_cron_descriptor(pyi_builder):
    pyi_builder.test_source("""
        from cron_descriptor import Options, get_description

        options = Options()
        options.locale_code = 'de_DE'
        assert get_description('* * * * *', options) == 'Jede Minute'
    """)


@importorskip("spellchecker")
def test_pyspellchecker(pyi_builder):
    pyi_builder.test_source("""
        from spellchecker import SpellChecker

        assert SpellChecker(language='en').correction('speling') == 'spelling'
    """)


@importorskip("docxcompose")
def test_docxcompose(pyi_builder):
    pyi_builder.test_source("""
        from docx import Document
        from docxcompose.composer import Composer

        document = Document()
        document.add_paragraph('Second document')

        # Reads docxcompose/templates/custom.xml
        composer = Composer(Document())
        composer.append(document)
        assert [p.text for p in composer.doc.paragraphs] == ['Second document']
    """)
