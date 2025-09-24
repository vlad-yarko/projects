import logging

logging.basicConfig(level=logging.DEBUG, filename='logs.log', filemode='w', format='%(asctime)s-%(message)s-%(levelname)s')

logger1 = logging.getLogger('logger1')
logger1.setLevel(logging.DEBUG)
logger1.debug('Debug message')

logger2 = logging.getLogger('logger2')
logger2.setLevel(logging.CRITICAL)
logger2.critical('Critical message')