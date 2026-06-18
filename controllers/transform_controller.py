from commands.transform_command import TransformCommand


class TransformController:

    def __init__(self, doc_controller):
        self.doc_controller = doc_controller

    def commit(self, layer, before_image, before_position, after_image, after_position, name="Transform"):
        command = TransformCommand(
            layer,
            before_image, before_position,
            after_image, after_position,
            name=name
        )
        self.doc_controller.push_command(command)