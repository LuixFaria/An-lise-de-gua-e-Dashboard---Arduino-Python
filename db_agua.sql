-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Tempo de geração: 03/12/2025 às 19:59
-- Versão do servidor: 10.4.32-MariaDB
-- Versão do PHP: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Banco de dados: `db_agua`
--

-- --------------------------------------------------------

--
-- Estrutura para tabela `amostra`
--

CREATE TABLE `amostra` (
  `ID_Amostra` int(11) NOT NULL,
  `ID_Ponto` int(11) NOT NULL,
  `Descricao` varchar(255) DEFAULT NULL,
  `Volts_Sensor` float NOT NULL,
  `Temperatura_Sensor` float NOT NULL,
  `Temperatura_Coleta` float NOT NULL,
  `Umidade` float NOT NULL,
  `Turbidez` float NOT NULL,
  `PH_Sensor` float NOT NULL,
  `PH_Fita` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `amostra`
--

INSERT INTO `amostra` (`ID_Amostra`, `ID_Ponto`, `Descricao`, `Volts_Sensor`, `Temperatura_Sensor`, `Temperatura_Coleta`, `Umidade`, `Turbidez`, `PH_Sensor`, `PH_Fita`) VALUES
(57, 1, 'TORNEIRA AO LADO DO L', 0, 27.7, 25, 60, 0, 4.98, 6),
(58, 2, 'POÇA D\'ÁGUA EM FRENTE AO Y', 0, 27.5, 33.3, 61.5, 180, 4.8, 5),
(59, 3, 'PERTO DO TRATAMENTO DE ÁGUA', 0, 27.6, 27.8, 60.6, 159.8, 5.19, 6),
(60, 4, 'BEBEDOURO DO L', 0, 27.9, 8.6, 60.2, 19, 4.99, 6),
(61, 5, 'TORNEIRA DO BANHEIRO MASCULINO', 0, 27.2, 25.3, 59.7, 11.12, 5.97, 5),
(62, 6, 'BEBEDOURO', 0, 27.3, 17.2, 60.1, 5.7, 5.7, 5),
(63, 7, 'PERTO DO LAGO', 0, 27, 25.9, 59.9, 160.21, 6.97, 6),
(64, 8, 'BEBEDOURO CORREDOR PREDIO B', 0, 25.8, 23.1, 56.4, 0, 6.33, 6),
(65, 9, 'BEBEDOURO HALL PREDIO B', 0, 25.7, 13.9, 58.2, 0, 6.52, 6),
(66, 10, 'BEBEDOURO CORREDOR PRINCIPAL PREDIO B', 0, 25.3, 11, 56.9, 54.59, 6.22, 6),
(67, 11, 'TORNEIRA BANHEIRO MASCULINO PREDIO B', 0, 25.6, 24.9, 56.6, 4.96, 6.33, 6),
(68, 12, 'BEBEDOURO FIM DO B', 0, 25.4, 22.2, 56.4, 2.49, 6.28, 6),
(69, 13, 'TORNEIRA DO LADO DE FORA DO PREDIO B', 0, 25.4, 26.6, 56.2, 0, 6.41, 6),
(70, 14, 'CONTRUCAO DO PREDIO DOS LABORATORIOS DE QUIMICA', 0, 24.8, 32, 56.3, 3000, 6.44, 5),
(71, 15, 'PRÉDIO B PRIMEIRO ANDAR', 8.7, 27.7, 15, 60, 0, 6.61, 6),
(72, 16, 'DUCHA QUADRA', 8.65, 27.5, 25.8, 60.7, 10.3, 6.38, 6),
(73, 17, 'LADO DA QUADRA DE AREIA', 8.65, 27.9, 10.9, 61.6, 5.11, 4.48, 5),
(74, 18, 'RUA DO POLIESPORTIVO', 8.31, 28, 33.6, 60.6, 129.21, 7, 5),
(75, 19, 'LABORATÓRIO DE QUIMICA', 8.68, 27.8, 25.4, 59.7, 2, 4.39, 6),
(76, 20, 'HORTA DA UNIFEI', 8.65, 28, 25.4, 59.8, 11, 4.11, 5),
(77, 21, 'PERTO DO CAIAQUE', 8.41, 27.9, 27.3, 59.6, 55.1, 5.57, 6),
(78, 22, 'BARRIL AO LADO DO BLOCO M', 0, 26.1, 26.1, 64, 0, 5.2, 6),
(79, 23, 'LAGO DA UNIFEI / LAGO DOS PATOS', 0, 25.9, 27.1, 67, 52, 8.5, 8),
(80, 24, 'TORNEIRA DE ÁGUA DA RUA DO BLOCO X', 0, 26, 26.8, 72, 0, 6.4, 7),
(81, 25, 'POÇA D\'ÁGUA PRÓXIMA A PREFEITURA DA UNIFEI', 0, 25.1, 33.7, 72, 141, 6.1, 7),
(82, 26, 'LAGUINHO DO BLOCO CEQUAM COM PEIXES', 0, 25.8, 25.2, 71, 33, 6.3, 7),
(83, 27, 'BEBEDOURO DOS LABORATÓRIOS DE QUÍMICA', 0, 25.4, 5.3, 68, 20, 6.2, 6),
(84, 28, 'POÇA D\'ÁGUA PRÓXIMA AO BLOCO C', 0, 25.9, 24.3, 70, 172, 5.7, 6),
(85, 29, 'BEBEDOURO DO RU', 17.4, 27.2, 27.2, 65, 4.2, 7.19, 6),
(86, 30, 'LAGO DA UNIFEI / LAGO DOS PATOS', 79.5, 27.5, 25.5, 63.3, 159.81, 6.55, 6),
(87, 31, 'CAIXA D\'ÁGUA', 157, 27.5, 25.8, 63.1, 30.69, 7.19, 6),
(88, 32, 'POÇA D\'ÁGUA PRÓXIMA AO RU', 141, 27.6, 26.2, 62.7, 307, 7.22, 6),
(89, 33, 'ÁGUA DO POTE DO CACHORRO PRÓXIMA AO RU', 126, 27.6, 21.4, 62.6, 30.69, 7.13, 6),
(90, 34, 'ÁGUA DA CANTINA DA COZINHA', 89, 27.6, 26.6, 62.3, 10, 7.19, 6),
(91, 35, 'ÁGUA DA GOTEIRA DO AR CONDICIONADO', 194, 27.5, 20, 63.1, 45, 7.12, 6),
(92, 36, 'POÇA D\'ÁGUA ENTRADA UNIFEI', 0, 28, 26, 60.6, 4.8, 8.6, 6),
(93, 37, 'LAGO UNIFEI', 0, 0, 24, 27.5, 69.1, 8.6, 5),
(94, 38, 'VALETA RUA', 0, 0, 25, 27.8, 67, 8.6, 5),
(95, 1, 'POÇA D\'ÁGUA LAGO', 0, 0, 26, 27.7, 67.4, 8.5, 5),
(96, 2, 'BEBEDOURO REITORIA', 0, 0, 26, 27.4, 68.4, 8.6, 5),
(97, 3, 'TORNEIRA BANHEIRO', 0, 27.6, 26, 66.2, 5, 7.8, 6),
(98, 4, 'TORNEIRA EXTERNA', 0, 27.5, 26.3, 66, 5, 7.9, 5),
(99, 5, 'TORNEIRA EM FRENTE A REITORIA', 0, 24, 24.1, 66.5, 7.1, 6.96, 7),
(100, 6, 'BEBEDOURO DE AGUA EM FRENTE O RU', 0, 24.2, 17.3, 66.5, 6.24, 7.02, 7),
(101, 7, 'LAGO UNIFEI', 0, 24.6, 29.2, 66.5, 12.3, 7.02, 6),
(102, 8, 'POÇA NO ESTACIONAMENTO', 0, 26.5, 26.1, 66.5, 9.49, 6.44, 6),
(103, 9, 'TORNEIRA AO LADO DA REITORIA', 0, 24.1, 23.5, 66.5, 7.1, 6.91, 7),
(104, 10, 'BEBEDOURO NO MUSEU DE CIÊNCIA E TECNOLOGIA', 0, 23.9, 14.7, 66.5, 6.24, 7.61, 7),
(105, 11, 'POÇA NA ENTRADA DA UNIFEI', 0, 27.1, 26.3, 66.5, 18.93, 7.19, 6),
(106, 12, 'BALDE PARA LAVAR PANO DE LIMPEZA DENTRO DO BLOCO B', 0, 26.3, 24.1, 67.5, 25.63, 7.4, 7),
(107, 13, 'BEBEDOURO B.3.1.1', 0, 25.9, 15.3, 67.5, 19.12, 7.3, 7),
(108, 14, 'TORNEIRA AO LADO DA BIM', 0, 27.5, 24, 69.2, 18.21, 7.33, 7),
(109, 15, 'BEBEDOURO I.2.1.1', 0, 28.1, 8.2, 65.4, 18.21, 7.4, 7),
(110, 16, 'ÁGUA DO LAGO (RAMPA DE BARCOS)', 0, 26.3, 26.9, 65.3, 30, 6.74, 6),
(111, 17, 'TANQUE ATRÁS DO RESTAURANTE UNIVERSITÁRIO', 0, 27, 26.6, 63.9, 18.89, 7.4, 7),
(112, 18, 'BANHEIRO AESSÍVEL AO LADO DO FEMININO PRG', 0, 26.2, 25.3, 64.8, 19.21, 7.06, 7),
(113, 48, 'Copo de Água', 7, 29, 19, 47, 30, 6, 6),
(114, 25, 'Copo com Agua e vinagre', 8, 27, 28, 48, 16, 2, 3),
(115, 25, 'Copo de água com bicarbonato', 8, 21, 28, 48, 30, 8, 8),
(117, 25, 'Copo de Água com Amaciante', 8, 22, 29, 48, 172, 6, 6),
(118, 25, 'Copo de Água com Limão', 8, 21, 28, 51, 254, 4, 3);

-- --------------------------------------------------------

--
-- Estrutura para tabela `ponto_coleta`
--

CREATE TABLE `ponto_coleta` (
  `ID_Ponto` int(11) NOT NULL,
  `Longitude` float NOT NULL,
  `Latitude` float NOT NULL,
  `Nome_Ponto` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `ponto_coleta`
--

INSERT INTO `ponto_coleta` (`ID_Ponto`, `Longitude`, `Latitude`, `Nome_Ponto`) VALUES
(1, -45.4525, -22.4129, 'PREDIO L'),
(2, -45.4496, -22.4123, 'PREDIO Y'),
(3, -45.4516, -22.4127, 'LAGO'),
(4, -45.4526, -22.4126, 'PREDIO L'),
(5, -45.4487, -22.413, 'BIBLIOTECA'),
(6, -45.4523, -22.4115, 'PREDIO K'),
(7, -45.4523, -22.4119, 'POÇA D\'ÁGUA'),
(8, -45.27, -22.245, 'PREDIO B'),
(9, -45.2658, -22.245, 'PREDIO B'),
(10, -45.2658, -22.2448, 'PREDIO B'),
(11, -45.2658, -22.2448, 'PREDIO B'),
(12, -45.2657, -22.2449, 'PREDIO B'),
(13, -45.2657, -22.2449, 'PREDIO B'),
(14, -45.2654, -22.2442, 'LABORATORIO DE QUIMICA'),
(15, -45.4496, -22.414, 'PREDIO B'),
(16, -45.4471, -22.4152, 'POLIESPORTIVO'),
(17, -45.4471, -22.4152, 'POLIESPORTIVO'),
(18, -45.4472, -22.4152, 'POÇA D\'ÁGUA'),
(19, -45.447, -22.4126, 'LABORATORIO DE QUIMICA'),
(20, -45.4508, -22.4126, 'LABORATORIO DE QUIMICA'),
(21, -45.451, -22.4118, 'LAGO'),
(22, -45.4483, -22.4117, 'PREDIO M'),
(23, -45.4481, -22.4127, 'LAGO'),
(24, -45.4476, -22.4134, 'PREDIO X'),
(25, -45.4472, -22.413, 'PREDIO PRG'),
(26, -45.4478, -22.4142, 'LAGO'),
(27, -45.2705, -22.2447, 'LABORATORIO DE QUIMICA'),
(28, -45.4509, -22.4118, 'PREDIO C'),
(29, -45.4504, -22.4118, 'RU'),
(30, -45.2704, -22.4129, 'LAGO'),
(31, -45.2705, -22.2447, 'RU'),
(32, -45.4514, -22.4132, 'RU'),
(33, -45.4486, -22.4049, 'RU'),
(34, -45.4504, -22.4138, 'RU'),
(35, -45.4518, -22.411, 'PREDIO B'),
(36, -45.4506, -22.4138, 'PORTARIA'),
(37, -45.452, -22.4114, 'LAGO'),
(38, -45.4506, -22.4132, 'FORA UNIFEI'),
(39, -45.4509, -22.4138, 'LAGO'),
(40, -45.4499, -22.411, 'PREDIO PRG'),
(41, -45.4507, -22.4138, 'PREDIO PRG'),
(42, -45.4519, -22.4114, 'PREDIO PRG'),
(43, -45.4522, -22.4132, 'PREDIO PRG'),
(44, -45.4503, -22.4116, 'RU'),
(45, -45.4504, -22.4129, 'LAGO'),
(46, -45.4499, -22.4137, 'PREDIO PRG'),
(47, -45.4498, -22.4138, 'PREDIO PRG'),
(48, -45.4495, -22.4137, 'PREDIO PRG'),
(49, -45.4486, -22.4137, 'PORTARIA'),
(50, -45.4498, -22.4137, 'PREDIO B'),
(51, -45.4498, -22.4137, 'PREDIO B'),
(52, -45.4498, -22.4137, 'BIM'),
(53, -45.4498, -22.4138, 'PREDIO I'),
(54, -45.447, -22.411, 'LAGO'),
(55, -45.447, -22.4138, 'RU'),
(56, -45.4509, -22.4114, 'PREDIO PRG');

--
-- Índices para tabelas despejadas
--

--
-- Índices de tabela `amostra`
--
ALTER TABLE `amostra`
  ADD PRIMARY KEY (`ID_Amostra`),
  ADD KEY `fk_ponto_amostra` (`ID_Ponto`);

--
-- Índices de tabela `ponto_coleta`
--
ALTER TABLE `ponto_coleta`
  ADD PRIMARY KEY (`ID_Ponto`);

--
-- AUTO_INCREMENT para tabelas despejadas
--

--
-- AUTO_INCREMENT de tabela `amostra`
--
ALTER TABLE `amostra`
  MODIFY `ID_Amostra` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=119;

--
-- AUTO_INCREMENT de tabela `ponto_coleta`
--
ALTER TABLE `ponto_coleta`
  MODIFY `ID_Ponto` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- Restrições para tabelas despejadas
--

--
-- Restrições para tabelas `amostra`
--
ALTER TABLE `amostra`
  ADD CONSTRAINT `fk_ponto_amostra` FOREIGN KEY (`ID_Ponto`) REFERENCES `ponto_coleta` (`ID_Ponto`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
