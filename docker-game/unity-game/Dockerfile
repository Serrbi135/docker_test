
FROM mcr.microsoft.com/windows:1809

RUN powershell -Command \
    Set-ExecutionPolicy Bypass -Scope Process -Force; \
    [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; \
    iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))

RUN choco install -y vcredist2019 directx

COPY . /game
WORKDIR /game

CMD ["In The Lyceum.exe"]