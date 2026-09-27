from agent.tools.search import (
    get_perfil,
    get_experiencia,
    get_proyectos,
    get_comunidades,
    get_preguntas_frecuentes,
)


def get_tools():
    return [
        get_perfil,
        get_experiencia,
        get_proyectos,
        get_comunidades,
        get_preguntas_frecuentes,
    ]