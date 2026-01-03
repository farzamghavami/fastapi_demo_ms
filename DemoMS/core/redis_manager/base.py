import redis.asyncio as aioredis
from typing import Union, Any, Callable
from abc import ABC, abstractmethod


class BaseRedis(ABC):
    """Interface for Redis.

    Attributes:
        connection (aioredis.Redis): Redis connection.
        address (str): Redis address.
        index (int): Redis database index.
        password (str): Redis password.
        ttl (int): Redis key expire time.
        pool (aioredis.ConnectionPool): Redis connection pool.


    Methods:
        set: Set value to Redis database.This method should be implemented in child class.
        get: Get value from Redis database.This method should be implemented in child class.
        delete: Delete key from Redis database
        update : Update value to Redis database if key exists.
        mget : Get multiple values from Redis database.

    """

    connection: aioredis.Redis = None  # type:ignore
    address: str = None  # type:ignore
    index: int = None  # type:ignore
    password: str = None  # type:ignore
    ttl: int = None  # type:ignore
    pool: aioredis.ConnectionPool = None  # type:ignore

    def __init__(self, address, password, index, ttl) -> None:
        BaseRedis.address = address
        BaseRedis.password = password
        BaseRedis.index = index
        BaseRedis.ttl = ttl

    @classmethod
    async def get_connection(cls) -> aioredis.Redis:
        """Connect to Redis server.

        Returns:
            aioredis.Redis: Redis connection.
        """
        if not cls.connection:
            cls.pool = aioredis.ConnectionPool.from_url(
                decode_responses=True, url=cls.address, db=int(cls.index)
            )
            cls.connection = aioredis.Redis(connection_pool=cls.pool)
        return cls.connection

    @abstractmethod
    async def set(
        self, key: Union[str, int], value: Any, ttl: int | None = None
    ) -> None:
        """Set value to Redis database.

        Args:
            key (Union[str,int]):  key to set value to.
            value (Any): value to set.
            ttl (int): expire time in seconds.
        """

    @abstractmethod
    async def get(self, key: Union[str, int]) -> Any:
        """Get value from Redis database.

        Args:
            key (Union[str,int]): key to get value from.

        Returns:
            Any: value from Redis database.
        """

    @classmethod
    async def delete(cls, key: str | int) -> None:
        """Delete key from Redis database.

        Args:
            key (Union[str,int]): key to delete from Redis database.
        """
        await cls.connection.delete(key)  # type:ignore

    @classmethod
    async def update(cls, key: str, value: Any) -> None:
        """If key exists, update value.

        Args:
            key (Union[str,int]): key to update.
            value (Any): value to update.
        """
        if await cls.connection.exists(key):
            await cls.set(key, value)  # type:ignore
        else:
            raise Exception("Key not found")

    @classmethod
    async def mget(cls, keys: list) -> list:
        """Get multiple values from Redis database.

        Args:
            keys (list): keys to get values from Redis database.

        Returns:
            list: values from Redis database.
        """
        result = []
        for item in keys:
            result.append(await cls.get(item))  # type:ignore

        return result

    @classmethod
    async def install_monitor_app(cls, event_handler: Callable):
        pubsub = cls.connection.pubsub()
        await pubsub.psubscribe(**{"__keyevent@0__:expired": event_handler})
        await pubsub.get_message(ignore_subscribe_messages=True, timeout=0.01)

    @classmethod
    async def clear(cls):
        await cls.connection.flushall()
