# Base class for prediction server

import logging
import zmq


# Create a context
#
#	context = zmq.Context()
#
class Base (object):
	cConnectionURL	=	"{protocol}://{hostname}:{port}"
	cLocalHost		=	"localhost"

	def __init__(self, context, hostname, port):
		self.logger			=	logging.getLogger('Base')
		#Default connection as client
		self.protocol		=	'tcp'
		self.connectionURL	=	Base.cConnectionURL.format(protocol = self.protocol, hostname = hostname, port = port)
		self.logger.info("Connection: %s", self.connectionURL)
		self.socket			=	None


	def __del__(self):
		self.logger.debug("Shutting down..")
		if (None != self.socket):
			self.logger.debug("Closing socket")
			self.socket.close()


	def initialise(self):
		self.logger.debug("Initialising")
		# 1) Create socket
		# 2) Connect the socket


	# Send Data
	def send(self, data, flags = 0):
		self.logger.debug("Sending (%s)....", data)
		self.socket.send(data, flags)

	# Receive Data
	def receive(self):
		self.logger.debug("Receiving....")
		data = self.socket.recv()
		self.logger.debug("Received (%s)....", data)
		return data
