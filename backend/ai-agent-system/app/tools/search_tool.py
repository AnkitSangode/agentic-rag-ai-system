class SearchTool:
    name = "search"
    description = "Use this when the question requires latest or real-time information"

    def run(self, input_data):
        query = input_data["query"]
        return ["result1", "result2"]