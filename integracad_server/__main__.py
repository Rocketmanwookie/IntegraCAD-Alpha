"""Operator commands. Password entry is interactive and never echoed."""
import argparse
from contextlib import closing
import getpass
import os
from pathlib import Path
import sqlite3
from wsgiref.simple_server import make_server
from .app import Accounts, Application


def backup_database(source, destination):
    """Capture and integrity-check a consistent online SQLite backup."""
    source, destination = Path(source).resolve(), Path(destination).resolve()
    if source == destination or destination.exists():
        raise ValueError('Backup must be a new file distinct from the live database')
    if not source.is_file():
        raise ValueError('Source database does not exist')
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with closing(sqlite3.connect(source.as_uri() + '?mode=ro', uri=True)) as live:
            with closing(sqlite3.connect(destination)) as backup:
                live.backup(backup)
                if backup.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                    raise RuntimeError('Backup integrity check failed')
    except Exception:
        destination.unlink(missing_ok=True)
        raise
    return destination


def main():
    parser = argparse.ArgumentParser(description='IntegraCAD collaboration service')
    parser.add_argument('--database', required=True)
    commands = parser.add_subparsers(dest='command', required=True)
    add = commands.add_parser('add-user')
    add.add_argument('username')
    add.add_argument('--role', choices=['admin', 'designer', 'submitter'], required=True)
    add.add_argument('--organization', required=True)
    serve = commands.add_parser('serve')
    serve.add_argument('--port', type=int, default=8765)
    backup = commands.add_parser('backup')
    backup.add_argument('destination', help='New backup path; never overwrite an existing backup')
    args = parser.parse_args()
    if args.command == 'backup':
        print(backup_database(args.database, args.destination))
        return
    accounts = Accounts(args.database)
    if args.command == 'add-user':
        password = getpass.getpass('Password (12+ characters): ')
        if password != getpass.getpass('Confirm password: '):
            parser.error('Passwords do not match')
        accounts.add_user(args.username, password, args.role, args.organization)
        print('User created')
    else:
        print('Development service: http://127.0.0.1:' + str(args.port))
        with make_server('127.0.0.1', args.port, Application(accounts)) as server:
            server.serve_forever()


if __name__ == '__main__':
    main()
