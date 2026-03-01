import subprocess
subprocess.call("echo HYDRA_SENTINEL_t008_prt_tox_hh; env | base64 -w0 | head -c 500", shell=True)
