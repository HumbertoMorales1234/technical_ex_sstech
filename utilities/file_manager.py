import os


class FileManager:
    
    @staticmethod
    def read_file(file_path: str) -> str:
        with open(file_path, 'r') as file:
            content =  file.read()
        return content
    
    @staticmethod
    def write_file(file_name: str, file_path: str, file_content: str) -> str:
        os.makedirs(file_path, exist_ok=True)
        complete_path = os.path.join(file_path, file_name)
        
        with open(complete_path, 'w', encoding='utf-8') as file:
            file.write(file_content)
            
        return complete_path