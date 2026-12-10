import ctypes
import time


def ctypes_getpid():
    # Imports the Standard C library
    libc = ctypes.CDLL("libc.so.6")

    # libc.getpid() returns the PID of the .py file currently executed
    libc.printf(b"Hallo aus C! PID: %d\n", libc.getpid())


def ctypes_prctl():
    libc = ctypes.CDLL("libc.so.6")
    print(f"waiting 60s, PID: {libc.getpid()}")
    # so apparently 15 is linux code for setting process name ...
    set_process_name_code = 15
    # prctl and code 15 to set process name
    libc.prctl(set_process_name_code, b"ctypes_process", 0, 0, 0)
    time.sleep(60)


def ctypes_sysinfo():
    libc = ctypes.CDLL("libc.so.6")

    class SysInfo(ctypes.Structure):
        _fields_ = [
            ("uptime", ctypes.c_long),
            ("loads", ctypes.c_ulong * 3),
            ("totalram", ctypes.c_ulong),
            ("freeram", ctypes.c_ulong),
            ("sharedram", ctypes.c_ulong),
            ("bufferedram", ctypes.c_ulong),
            ("totalswap", ctypes.c_ulong),
            ("freeswap", ctypes.c_ulong),
            ("procs", ctypes.c_ushort),
            ("pad", ctypes.c_char * 22),
        ]

    info = SysInfo()
    libc.sysinfo(ctypes.byref(info))
    print(f"Uptime: {info.uptime // 3600} h, Processes: {info.procs}")


def ctypes_references():
    x = []
    y = x
    print(f" x references = {ctypes.c_ssize_t.from_address(id(x)).value}")
    print(f" y references = {ctypes.c_ssize_t.from_address(id(y)).value}")


ctypes_references()
