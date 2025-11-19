import re
import asyncio
from playwright.sync_api import Page, expect
from params import TEST_USERS, SELECTORS, PARAM_BASE_URL

def test_create_case(page: Page):
    # DO THE LOGIN PAGE
    page.goto(PARAM_BASE_URL)

    page.set_viewport_size({"width": 1920, "height": 1080})

    page.locator('input[name="form[BSUBMIT]"]').click()
    page.locator('input[name="form[USR_USERNAME]"]').type('cochalo')
    page.locator('input[name="form[USR_PASSWORD_MASK]"]').press_sequentially('sample', delay=100)

    page.locator('input[name="form[USER_ENV]"]').type('lbc')
    page.locator('select[name="form[USER_LANG]"]').select_option(value='es')
    page.locator('input[name="form[BSUBMIT]"]').click()


    # CREATE THE NEW CASE
    frame_general = page.frame_locator('#casesFrame')

    frame_general.locator('.v-btn-request').click()
    frame_general.locator('.card-body').click()
    frame_general.locator('.card-body').click()


    # SET THE VALUE TO FORM 1
    frame_case = frame_general.frame_locator('iframe[title="xIFrame"]')
    frame_dynaform = frame_case.frame_locator('#openCaseFrame')


    frame_dynaform.locator('select[name="form[sucursal]"]').select_option(value='COCHABAMBA') 
    page.wait_for_timeout(1500)
    frame_dynaform.locator('select[name="form[agencia]"]').select_option(value='COCHABAMBA') 
    page.wait_for_timeout(1500)
    frame_dynaform.locator('select[name="form[tipoDeEntrega]"]').select_option(value='DIGITAL/FISICO')
    page.wait_for_timeout(1500)


    frame_dynaform.locator('select[name="form[sucursalEntrega]"]').select_option(value='LA PAZ')
    page.wait_for_timeout(1500)
    frame_dynaform.locator('select[name="form[agenciaEntrega]"]').select_option(value='LA PAZ')

    frame_dynaform.locator('select[name="form[solicitudUrgente]"]').select_option(value='SI')
    frame_dynaform.locator('select[name="form[motivo]"]').select_option(value='OTROS')
    frame_dynaform.locator('textarea[name="form[otroMotivo]"]').press_sequentially('mi otro motivo', delay=100)
    
    # Stear valor en un suggest
    #page.wait_for_timeout(1000)
    frame_dynaform.locator('#producto .select2-selection--single').click()
    page.wait_for_timeout(1000)
    # Luego escribir en el search
    frame_dynaform.locator('.select2-search__field').fill('AERONAVEGACION')
    page.wait_for_timeout(1000)
    # Selecciona 2da opcion
    frame_dynaform.locator('.select2-results__option').nth(1).click()

    

    #objeto = get_parent_locator(frame_dynaform.locator('select[id="form[producto]"]'))
    #objeto.dispatch_event('click');





    frame_dynaform.locator('button[id="form[buttonContinuarSolicitud]"]').click()
    
    page.wait_for_timeout(8000)