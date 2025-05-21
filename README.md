Solution requirements

    Automated testing with test coverage
    Automated deployment to staging environment
    Automated deployment to production environments with manual approvement
    Both staging and production environment hosted in Kubernetes as separate namespaces
    Development should use an SQLite database for simplicity
    Staging and production should use a postgres database
    Staging and production should use Gunicorn (https://gunicorn.org/ 
    Source code should not be stored in the container hosted in Kubernetes
    Container images should be stored in GitLab container registry
    Local GitLab EE must be used for git repository
    Local Kubernets must be used for hosting the application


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






#install the gitlab-runner
    curl -L https://packages.gitlab.com/install/repositories/runner/gitlab-runner/script.deb.sh | sudo bash
    sudo apt-get install gitlab-runner
    gitlab-runner 

#setup the gitlab runner
sudo gitlab-runner register -n \
    --url "https://gitlab.internal.uia.no" \
    --registration-token glrt-t3_39Ex9BSmgmB21KaNAc96 \
    --executor docker \
    --description "My Docker Runner" \
    --docker-image "docker:24.0.5" \
    --docker-privileged \
    --docker-volumes "/certs/client"
  
#setup gitlab-runner to always run
    sudo systemctl start gitlab-runner
    sudo systemctl enable gitlab-runner
    sudo systemctl status gitlab-runner
    gitlab-runner status





