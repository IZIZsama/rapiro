#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RAPIRO Controller 起動スクリプト
––ポート一覧表示機能付き––
"""

import sys
import argparse
from serial.tools import list_ports
from rapiro_controller.gui import App

def list_serial_ports():
    """使用可能なシリアルポート一覧を取得"""
    return [port.device for port in list_ports.comports()]

def main():
    parser = argparse.ArgumentParser(description="RAPIRO Controller App")
    parser.add_argument(
        "--port", "-p",
        help="シリアルポート名を指定 (例: COM3)"
    )
    parser.add_argument(
        "--list-ports", "-l",
        action="store_true",
        help="使用可能なシリアルポート一覧を表示して終了"
    )
    args = parser.parse_args()

    if args.list_ports:
        ports = list_serial_ports()
        if ports:
            print("使用可能なシリアルポート:")
            for p in ports:
                print(" ", p)
        else:
            print("使用可能なシリアルポートが見つかりませんでした。")
        sys.exit(0)

    if not args.port:
        parser.error("引数 --port/-p を指定してください （例: --port COM3）")

    # GUIアプリを起動
    app = App(port=args.port)
    app.mainloop()

if __name__ == "__main__":
    main()
