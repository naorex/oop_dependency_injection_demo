import sqlite3
from abc import ABCMeta, abstractmethod
from sqlite3 import Connection
from typing import Any

import requests


class UserRepository(metaclass=ABCMeta):
    """抽象基底クラスを用いたインターフェース。
    これの派生クラスは、引数が user_id の get_user_by_id メソッドを実装する必要を持たせる事が出来る。
    """

    @abstractmethod
    def get_user_by_id(self, user_id: str) -> dict[str, Any]:
        pass


class DBUserRepository(UserRepository):
    """派生クラス"""

    def __init__(self, db_con: Connection) -> None:
        self.db_con = db_con

    def get_user_by_id(self, user_id: str) -> dict[str, Any]:
        cur = self.db_con.cursor()
        cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cur.fetchone()
        return {"user_id": user[0], "name": user[1], "email": user[2]}


class APIUserRepository(UserRepository):
    """派生クラス"""

    def __init__(self, url: str) -> None:
        self.url = url

    def get_user_by_id(self, user_id: str) -> dict[str, Any]:
        res = requests.get(f"{self.url}/user/{user_id}")
        return res.json()


class Service:
    """インターフェースの実装により、DB or API どちらでも get_user_by_id メソッドが使える設計になっていて便利。
    （インターフェースのみに依存した状態）"""

    def __init__(self, user_repository: UserRepository) -> None:
        self.user_repository = user_repository

    def display_user_info(self, user_id: str) -> None:
        user = self.user_repository.get_user_by_id(user_id)
        print(f"名前: {user['name']} | メールアドレス: {user['email']}")


def main():
    # APIから取得
    # url = "http://127.0.0.1:5000"
    # user_repository = APIUserRepository(url)

    # DBから取得
    db_con = sqlite3.connect("my_database.db")
    user_repository = DBUserRepository(db_con)

    # 取得方法に関わらず不変
    service = Service(user_repository)
    service.display_user_info("eq2qsda2k4")


if __name__ == "__main__":
    main()
