class DocumentError(Exception):
    pass


class InvalidDocumentIdError(DocumentError):
    pass


class UnsupportedDocumentError(DocumentError):
    pass


class EmptyDocumentError(DocumentError):
    pass


class InvalidChunkConfigError(ValueError):
    pass
