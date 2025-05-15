/
├── Presentation.mp4
├── Presentation.pdf
├── Process_Guide.pdf
├── Setup_Guide.pdf
├── Appendices/
│   ├── docker/
│   │   ├── Dockerfile
│   │   └── entrypoint.sh
│   ├── k8s/
│   │   ├── staging/
│   │   ├── production/
│   │   └── secrets/
│   ├── source-code/
│   │   ├── app/
│   │   └── tests/
│   └── requirements.txt
├── gitlab-ci.yml   <- must be in root to function>
├── individual-reports/ <- Tenker vi bare setter dette inn i hoved rapporten slik vi har gjort i de andre fagene, med mindre noen har noe imot det.>
│   ├── Sondre-report.pdf
│   ├── Mak-report.pdf
│   ├── Arne-report.pdf
│   ├── Cosier-report.pdf
│   └── Oscar-report.pdf
└── ...









docker build -t flask-base -f Appendices/docker/Dockerfile.base .
    if you get/entrypoint.sh error, check LV vs CRLF on EOL settings
docker build -t flask-dev -f Appendices/docker/Dockerfile.dev .
docker build -t flask-stage -f Appendices/docker/Dockerfile.stage .

docker run -p 5000:5000 flask-dev
docker run -p 5000:5000 flask-stage
