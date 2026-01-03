import grpc
from dataclasses import dataclass
from typing import Callable, Any, Optional, TypeVar, Generic
from grpc._channel import Channel
from grpc.aio._server import Server
import asyncio


class GrpcComposer:
    def __init__(self, service_provider: Callable, servicer: object):
        self.service_provider = service_provider
        self.servicer = servicer

    def add_to_service_provider(self, server: Server):
        self.service_provider(self.servicer, server)


class GrpcConnector:

    def __init__(self, server_url: str):
        self.server_url = server_url
        self.composers: list[GrpcComposer] = []
        self.server: Optional[Server] = None

    def add_composer(self, composer: GrpcComposer):
        self.composers.append(composer)

    async def serve(self):
        self.server = grpc.aio.server()
        for composer in self.composers:
            composer.add_to_service_provider(self.server)
        self.server.add_insecure_port(self.server_url)
        print("Start Grpc Server")
        await self.server.start()
        await self.server.wait_for_termination()

    async def stop(self):
        await self.server.stop(0)  # type:ignore
