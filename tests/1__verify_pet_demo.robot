*** Settings ***
Library    RequestsLibrary

*** Variables ***
${BASE_URL}=    https://petstore.swagger.io
${API_KEY}=    special-key

*** Test Cases ***
Test Find Valid Pet By Id
    Create Session    alias=petstore     url=${BASE_URL}
    ${response}    GET On Session    alias=petstore     url=/v2/pet/10    expected_status=200
    Log    ${response}
    Log    ${response.status_code}
    Log    ${response.text}
    Log    ${response.json()}
    Log    ${response.json()["id"]}
    Log    ${response.json()["name"]}
    Log     ${response.json()["category"]["id"]}

    Should Be Equal As Strings    ${response.json()["id"]}    10