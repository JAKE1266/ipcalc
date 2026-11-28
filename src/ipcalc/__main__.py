"""支持 ``python -m ipcalc`` 直接运行。"""

import sys

from ipcalc.cli import main

if __name__ == "__main__":
    sys.exit(main())
