"""A small gRPC client for the prediction service of OpenVINO Model Server."""
import grpc
import numpy as np

import ovms_predict_pb2 as pb

# TensorFlow data type numbers, and the field that holds the values when they are not sent as raw bytes
DTYPES = {
    1: (np.float32, 'float_val'),
    2: (np.float64, 'double_val'),
    3: (np.int32, 'int_val'),
    4: (np.uint8, 'int_val'),
    5: (np.int16, 'int_val'),
    6: (np.int8, 'int_val'),
    9: (np.int64, 'int64_val'),
}
DTYPE_NUMBERS = {np.dtype(dtype): number for number, (dtype, _) in DTYPES.items()}


def to_tensor(value):
    """Convert a numpy array to a tensor message."""
    array = np.asarray(value)
    if array.dtype not in DTYPE_NUMBERS:
        raise TypeError(f"Unsupported input type: {array.dtype}")
    return pb.Tensor(
        dtype=DTYPE_NUMBERS[array.dtype],
        tensor_shape=pb.TensorShape(dim=[pb.TensorShape.Dim(size=size) for size in array.shape]),
        tensor_content=array.tobytes(),
    )


def to_array(tensor):
    """Convert a tensor message to a numpy array."""
    if tensor.dtype not in DTYPES:
        raise TypeError(f"Unsupported output type: {tensor.dtype}")
    dtype, field = DTYPES[tensor.dtype]
    shape = [dim.size for dim in tensor.tensor_shape.dim]
    if tensor.tensor_content:
        return np.frombuffer(tensor.tensor_content, dtype=dtype).reshape(shape)
    values = np.array(getattr(tensor, field), dtype=dtype)
    # One value can stand for a whole tensor
    return np.full(shape, values[0]) if values.size == 1 else values.reshape(shape)


class OvmsClient:
    def __init__(self, url):
        # Images and model outputs can be larger than the 4 MB that gRPC allows by default
        self.channel = grpc.insecure_channel(url, options=[
            ('grpc.max_send_message_length', -1),
            ('grpc.max_receive_message_length', -1),
        ])
        self._predict = self.channel.unary_unary(
            '/tensorflow.serving.PredictionService/Predict',
            request_serializer=pb.PredictRequest.SerializeToString,
            response_deserializer=pb.PredictResponse.FromString,
        )

    def predict(self, inputs, model_name, model_version=0, timeout=10.0):
        """Run a model. Returns its output as an array, or a dictionary of arrays when it has several.

        Version 0 means the newest version of the model.
        """
        spec = pb.ModelSpec(name=model_name)
        if model_version:
            spec.version.value = model_version
        request = pb.PredictRequest(model_spec=spec, inputs={name: to_tensor(value) for name, value in inputs.items()})
        response = self._predict(request, timeout=timeout)
        outputs = {name: to_array(tensor) for name, tensor in response.outputs.items()}
        return next(iter(outputs.values())) if len(outputs) == 1 else outputs


def make_grpc_client(url):
    return OvmsClient(url)
