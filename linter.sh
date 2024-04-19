#!/bin/bash

# Uses pycodestyle to enforce pep8
pycodestyle blog_app/*.py --ignore=E501 --show-source > lintreport.txt

#Linting jinja
djlint blog_app/templates/ --profile=jinja --ignore "H005, H030, H031" >> lintreport.txt
