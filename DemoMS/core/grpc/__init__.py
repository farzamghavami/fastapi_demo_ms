from .Frame.manager import GrpcManager
from .proto.base_proto_pb2_grpc import GrpcHandlerStub, add_GrpcHandlerServicer_to_server
from concurrent import futures
import grpc
from .Frame.connector import GrpcConnector, GrpcComposer, GrpcConfigs
from .Frame.router import GrpcRouter, METHODS

router = GrpcRouter()

composer = GrpcComposer(
    stub=GrpcHandlerStub,
    service_provider=add_GrpcHandlerServicer_to_server,
    servicer=GrpcManager(router=router),
)


# connector = GrpcConnector(
#     server=grpc.aio.server(),
#     composers=[composer],
#     configs=GrpcConfigs("0.0.0.0:50051"),
# )

async def serve():
    server = grpc.aio.server()
    add_GrpcHandlerServicer_to_server(GrpcManager(router=router), server)
    server.add_insecure_port('0.0.0.0:50051')
    print('Starting server......')
    await server.start()
    await server.wait_for_termination()
