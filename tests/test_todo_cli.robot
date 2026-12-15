*** Settings ***
Library    Process
Library    Collections
Library    OperatingSystem

*** Variables ***
${TODO_CMD}    python
@{TODO_ARGS}    -m    todo_cli.cli.main
${TEMP_FILE}    ${CURDIR}/temp_tasks.json

*** Test Cases ***
Test Add Two Tasks Mark One Done And List
    # Setup: clean temp file
    ${file_exist}    Run Keyword And Return Status    File Should Exist    ${TEMP_FILE}
    Run Keyword If    ${file_exist}    Remove File    ${TEMP_FILE}
    &{ENV}    Get Environment Variables
    Set To Dictionary    ${ENV}    PYTHONPATH=${CURDIR}/../src

    # Add first task
    ${result1}=    Run Process    ${TODO_CMD}    @{TODO_ARGS}    --file    ${TEMP_FILE}    add    Première\ tâche    env=${ENV}
    Should Be Equal As Integers    ${result1.rc}    0
    Should Contain    ${result1.stdout}    Tâche ajoutée : 1 | [ ] Première tâche

    # Add second task
    ${result2}=    Run Process    ${TODO_CMD}    @{TODO_ARGS}    --file    ${TEMP_FILE}    add    Deuxième\ tâche    env=${ENV}
    Should Be Equal As Integers    ${result2.rc}    0
    Should Contain    ${result2.stdout}    Tâche ajoutée : 2 | [ ] Deuxième tâche

    # Mark first task as done
    ${result_done}=    Run Process    ${TODO_CMD}    @{TODO_ARGS}    --file    ${TEMP_FILE}    done    1    env=${ENV}
    Should Be Equal As Integers    ${result_done.rc}    0
    Should Contain    ${result_done.stdout}    Tâche 1 | [x] Première tâche

    # List tasks and verify output
    ${result_list}=    Run Process    ${TODO_CMD}    @{TODO_ARGS}    --file    ${TEMP_FILE}    list    env=${ENV}
    Should Be Equal As Integers    ${result_list.rc}    0
    Should Contain    ${result_list.stdout}    1 | [x] Première tâche
    Should Contain    ${result_list.stdout}    2 | [ ] Deuxième tâche

    # Cleanup
    Remove File    ${TEMP_FILE}