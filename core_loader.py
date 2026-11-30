"""Make the private `tdf_core` package importable.

Locally: `pip install -e <path to the private repo>` and nothing else is needed.
On Streamlit Cloud: the private package is installed at startup from the private
GitHub repo using a read-only token kept in Streamlit *secrets* (never in this repo):

    TDF_CORE_TOKEN = "github_pat_..."     # read-only, with read access to the private repo
    TDF_CORE_REPO  = "pfizer-maryoelkers/financial-automation-project"   # optional
    TDF_CORE_REF   = "split-package"                                           # optional: tag/branch/commit
"""
import importlib
import subprocess
import sys

import streamlit as st

DEFAULT_REPO = "pfizer-maryoelkers/financial-automation-project"


def _secret(name: str, default: str = "") -> str:
    try:
        return str(st.secrets.get(name, default))
    except Exception:  # no secrets file configured
        return default


@st.cache_resource(show_spinner="Installing the processing engine (first start only)...")
def _install_core() -> None:
    token = _secret("TDF_CORE_TOKEN")
    if not token:
        raise RuntimeError(
            "The processing engine (tdf_core) is not installed and no TDF_CORE_TOKEN secret is set. "
            "Locally run `pip install -e <path to the private repo>`; on Streamlit Cloud add "
            "TDF_CORE_TOKEN to the app's secrets."
        )
    repo, ref = _secret("TDF_CORE_REPO", DEFAULT_REPO), _secret("TDF_CORE_REF", "split-package")
    url = f"git+https://x-access-token:{token}@github.com/{repo}.git@{ref}"
    result = subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", url],
                            capture_output=True, text=True)
    if result.returncode != 0:
        # never echo the token back
        raise RuntimeError("Could not install tdf_core: "
                           + (result.stderr or "").replace(token, "***")[-600:])
    importlib.invalidate_caches()


def ensure_core() -> None:
    try:
        import tdf_core  # noqa: F401
    except ImportError:
        try:
            _install_core()
            import tdf_core  # noqa: F401
        except Exception as e:
            st.error(str(e))
            st.stop()
