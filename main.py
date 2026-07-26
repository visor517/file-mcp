"""
MCP-сервер для работы с файлами (учебный проект).

Запуск:
    python main.py

Сервер работает через STDIO (JSON-RPC 2.0).
Roo Code (или другой MCP-клиент) запускает этот скрипт как подпроцесс
и общается с ним через stdin/stdout.
"""

from pathlib import Path

from mcp.server import FastMCP

# Создаём экземпляр MCP-сервера
mcp = FastMCP("file-mcp")


@mcp.tool()
def read_file(path: str) -> str:
    """Прочитать содержимое файла.

    Args:
        path: Путь к файлу (относительный или абсолютный).

    Returns:
        Содержимое файла в виде строки.

    Raises:
        FileNotFoundError: Если файл не существует.
        IsADirectoryError: Если указанный путь — это директория.
    """
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")
    if file_path.is_dir():
        raise IsADirectoryError(f"Указанный путь — это директория: {path}")
    return file_path.read_text(encoding="utf-8")


@mcp.tool()
def write_file(path: str, content: str) -> str:
    """Записать содержимое в файл.

    Создаёт файл, если он не существует, или перезаписывает существующий.
    Автоматически создаёт родительские директории, если их нет.

    Args:
        path: Путь к файлу (относительный или абсолютный).
        content: Содержимое для записи.

    Returns:
        Сообщение об успешной записи.

    Raises:
        IsADirectoryError: Если указанный путь — это директория.
    """
    file_path = Path(path)
    if file_path.is_dir():
        raise IsADirectoryError(f"Указанный путь — это директория: {path}")
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")
    return f"Файл записан: {path}"


def main() -> None:
    """Точка входа: запускает MCP-сервер через STDIO."""
    mcp.run()


if __name__ == "__main__":
    main()
