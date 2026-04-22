class StreamingFileReader:
    def __init__(self, file_path, chunk_size=1024):
        self.file_path = file_path
        self.chunk_size = chunk_size
        self.file = open(self.file_path, 'r')

    def read(self):
        while True:
            chunk = self.file.read(self.chunk_size)
            if not chunk:
                break
            yield chunk

    def close(self):
        self.file.close()

def main():
    file_path = 'example.txt'
    reader = StreamingFileReader(file_path)
    for chunk in reader.read():
        print(chunk)
    reader.close()

class BufferedFileReader:
    def __init__(self, file_path, buffer_size=1024):
        self.file_path = file_path
        self.buffer_size = buffer_size
        self.file = open(self.file_path, 'r')
        self.buffer = ''

    def read(self):
        while True:
            chunk = self.file.read(self.buffer_size)
            if not chunk:
                break
            self.buffer += chunk
            yield self.buffer
            self.buffer = ''

    def close(self):
        self.file.close()

def test_buffered_reader():
    file_path = 'example.txt'
    reader = BufferedFileReader(file_path)
    for chunk in reader.read():
        print(chunk)
    reader.close()

class StreamReader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.file = open(self.file_path, 'r')

    def read(self):
        return self.file.read()

    def close(self):
        self.file.close()

def test_stream_reader():
    file_path = 'example.txt'
    reader = StreamReader(file_path)
    print(reader.read())
    reader.close()

if __name__ == '__main__':
    main()
    test_buffered_reader()
    test_stream_reader()