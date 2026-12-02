class DocumentPipeline:

    def __init__(
        self,
        storage,
        registry,
        repository,
    ):
        self.storage = storage
        self.registry = registry
        self.repository = repository

    def process(self, job):

        # 1. Retrieve original document
        file_path = self.storage.download(job.s3_key)

        # 2. Validate and identify file type
        file_type = self.detect_file_type(file_path)

        # 3. Select parser
        parser = self.registry.select(file_type)

        # 4. Parse document
        result = parser.parse(
            file_path,
            job.options,
        )

        # 5. Store normalized result
        output_key = self.storage.save_result(
            job.document_id,
            result.model_dump(),
        )

        # 6. Update processing status
        self.repository.complete_job(
            job.id,
            output_key,
        )

        return result
