*** Settings ***
Library       ../resources/library/helper.py


*** Test Cases ***
TC1
    ${res}     Add    4    4
    Log To Console    ${res}