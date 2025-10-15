from base.models import VehiclesModel
from base.core import Vehicles


def virtual_agent(question):

    try:
        # Mark
        if any(word in question.lower() for word in ['mostre as marcas', 'quais marcas', 'lista com as marcas',
                                                     'lista de marcas', 'retorne as marcas', 'qual marca',
                                                     'marca', 'marca de carros', 'marca de veículos']):

            response_mark = []
            response_db_mark = VehiclesModel.objects.all()

            for result_mark in response_db_mark:
                response_mark.append((f'Marca: {result_mark.mark}, Modelo: {result_mark.model}, '
                                      f'Ano: {result_mark.year}, Cor: {result_mark.color}, '
                                      f'Quilometragem: {int(result_mark.mileage)}, Preço: {result_mark.value}'))

            return (f'Em relação à sua pergunta sobre marcas, irei listar as marcas de veículos mais pesquisadas: '
                    f'{response_mark}. Posso ajudar em mais alguma coisa relacionado as marcas de veículos?')

        # Model
        elif any(word in question.lower() for word in ['mostre os modelos', 'quais modelos', 'lista com os modelos',
                                                       'lista de modelos', 'retorne os modelos', 'qual modelo',
                                                       'modelo', 'modelo de carros', 'modelo de veículos']):

            response_model = []
            response_db_model = VehiclesModel.objects.all()

            for result_model in response_db_model:
                response_model.append((f'Marca: {result_model.mark}, Modelo: {result_model.model}, '
                                      f'Ano: {result_model.year}, Cor: {result_model.color}, '
                                       f'Quilometragem: {int(result_model.mileage)}, Preço: {result_model.value}'))

            return (f'Vou estar listando logo abaixo uma sequência de modelos de veículos, caso queira posso melhorar '
                    f'trazendo um retorno mais direto, basta detalhar sua pergunta. Segue a lista de modelos de carros: '
                    f'{response_model}')

        # Year
        elif any(word in question.lower() for word in ['ano', 'anos', 'idade', 'idades', 'antigo', 'antigos',
                                                       'novo', 'novos', 'quais são os anos', 'qual ano']):

            response_year = []
            response_db_year = VehiclesModel.objects.all().order_by('-year')

            for result_year in response_db_year:
                response_year.append((f'Marca: {result_year.mark}, Modelo: {result_year.model}, '
                                      f'Ano: {result_year.year}, Cor: {result_year.color}, '
                                      f'Quilometragem: {int(result_year.mileage)}, Preço: {result_year.value}'))

            return (f'Aqui está uma sequencia dos veículos mais novos para os mais antigos, isso de acordo com ano de '
                    f'fabricação de cada modelo. Lista: {response_year}')

        # Motorization
        elif any(word in question.lower() for word in ['motorização', 'motorizacao', 'potência', 'potencia', 'potente',
                                                       'rápido', 'rapido', 'veloz', 'velozes', 'devagar', 'lento',
                                                       'qual motorização', 'quais motorizações']):

            response_motorization = []
            response_db_motorization = VehiclesModel.objects.all().order_by('-motorization')

            for result_motorization in response_db_motorization:
                response_motorization.append((f'Marca: {result_motorization.mark}, Modelo: {result_motorization.model},'
                                              f'Ano: {result_motorization.year}, Cor: {result_motorization.color},'
                                              f'Quilometragem: {int(result_motorization.mileage)}, '
                                              f'Preço: {result_motorization.value}'))

            return (f'A seguir, apresentarei uma lista de veículos organizada de acordo com sua potência, iniciando '
                    f'pelos modelos mais potentes até os de menor desempenho. Lista: {response_motorization}')

        # Fuel
        elif any(word in question.lower() for word in ['gasolina', 'álcool', 'alcool', 'etanol', 'diesel',
                                                       'combustível', 'combustivel', 'gás', 'gas', 'flex',
                                                       'quais são os combustíveis', 'quais são os combustiveis']):

            response_fuel = []
            response_db_fuel = VehiclesModel.objects.all()

            for result_fuel in response_db_fuel:
                response_fuel.append((f'Marca: {result_fuel.mark}, Modelo: {result_fuel.model}, Ano: {result_fuel.year},'
                                      f'Cor: {result_fuel.color}, Quilometragem: {int(result_fuel.mileage)}, '
                                      f'Preço: {result_fuel.value}'))

            return f'Segue a lista de veículos e combustíveis utilizado pelos mesmos. {response_fuel}'

        # Color
        elif any(word in question.lower() for word in ['cor', 'tinta', 'pintura', 'tintura', 'qual cor', 'quais cores'
                                                       'quais são as cores', 'mostre as cores', 'retorne as cores']):

            response_color = []
            response_db_color = VehiclesModel.objects.all()

            for result_color in response_db_color:
                response_color.append((f'Marca: {result_color.mark}, Modelo: {result_color.model}, '
                                       f'Ano: {result_color.year}, Cor: {result_color.color}, '
                                       f'Quilometragem: {int(result_color.mileage)}, Preço: {result_color.value}'))

            return (f'Com base em nossas pesquisas, siga logo abaixo os modelos de carros juntamente com suas '
                    f'respectivas cores. {response_color}')

        # Mileage
        elif any(word in question.lower() for word in ['quilometragem', 'kms', 'mileage', 'quantos kms',
                                                       'qual é a quilometragem', 'qual é os kms']):

            response_mileage = []
            response_db_mileage = VehiclesModel.objects.all().order_by('mileage')

            for result_mileage in response_db_mileage:
                response_mileage.append((f'Marca: {result_mileage.mark}, Modelo: {result_mileage.model}, '
                                         f'Ano: {result_mileage.year}, Cor: {result_mileage.color},'
                                         f'Quilometragem: {int(result_mileage.mileage)}, Preço: {result_mileage.value}'))

            return (f'Acompanhe o retorno dos veículos juntamente com suas respectivas quilometragens. A apresentação '
                    f'será iniciada pelos carros com menor quilometragem, seguindo em ordem crescente até os de maior '
                    f'quilometragem. {response_mileage}')

        # Number_ports
        elif any(word in question.lower() for word in ['porta', 'portas', 'porta-malas', 'ports', 'quantas portas',
                                                       'duas portas', 'quatro portas', 'cinco portas',
                                                       'quais são as portas', 'quantidade de portas']):

            response_number_ports = []
            response_db_number_ports = VehiclesModel.objects.all()

            for result_number_ports in response_db_number_ports:
                response_number_ports.append((f'Marca: {result_number_ports.mark}, Modelo: {result_number_ports.model},'
                                              f'Ano: {result_number_ports.year}, Cor: {result_number_ports.color},'
                                              f'Quilometragem: {int(result_number_ports.mileage)}, '
                                              f'Preço: {result_number_ports.value}'))

            return (f'A maioria dos veículos possui entre duas e quatro portas, desconsiderando o compartimento do '
                    f'porta-malas. Acompanhe, a seguir, os resultados das buscas referentes à quantidade de portas '
                    f'dos veículos. {response_number_ports}')

        # Transmissions
        elif any(word in question.lower() for word in ['transmissão', 'marcha', 'cambio', 'transmission',
                                                       'quantas marchas', 'cinco marcha', 'quatro marcha',
                                                       'três marcha', 'CVT', 'manual', 'automático', 'automatico']):

            response_transmission = []
            response_db_transmission = VehiclesModel.objects.all()

            for result_transmission in response_db_transmission:
                response_transmission.append((f'Marca: {result_transmission.mark}, Modelo: {result_transmission.model},'
                                              f'Ano: {result_transmission.year}, Cor: {result_transmission.color},'
                                              f'Quilometragem: {int(result_transmission.mileage)}, '
                                              f'Preço: {result_transmission.value}'))

            return (f'Acompanhe a devolutiva que descreve os veículos e seus respectivos tipos de transmissão '
                    f'{response_transmission}. Posso te ajudar em algum outro ponto?')

        # Values
        elif any(word in question.lower() for word in ['qual valor', 'me mostre os preços', 'mais caro', 'mais barato',
                                                       'valor', 'preço', 'quais são os valores', 'menor valor',
                                                       'enconta']):

            response_value = []
            response_db_value = VehiclesModel.objects.all().order_by('-value')

            for result_value in response_db_value:
                response_value.append((f'Marca: {result_value.mark}, Modelo: {result_value.model}, '
                                       f'Ano: {result_value.year}, Cor: {result_value.color}, '
                                       f'Quilometragem: {int(result_value.mileage)}, Preço: {result_value.value}'))

            return (f'Acompanhe o retorno, no qual será apresentada a ordem dos veículos, do maior para o de menor '
                    f'valor. {response_value}. Deseja auxílio em algo a mais?')

        else:
            return (f'Por gentileza, poderia especificar sua pergunta com mais detalhes? Dessa forma, poderei '
                    f'respondê-la de maneira mais precisa e adequada.')

    except Exception as error:
        raise error


print('Olá, meu nome é Márcia, sou a assistente virtual. Em que posso te ajudar?')

while True:

    question_customer = input('Pergunta:')

    if any(key in question_customer.lower() for key in ['sair', 'fechar', 'encerrar', 'close', 'exit', 'break']):

        print('Agradecemos por utilizar nosso sistema de agente virtual. Até breve!')
        break

    response = virtual_agent(question_customer)
    print(f'Resposta da Assistente: \033[92m{response}\033[0m')

