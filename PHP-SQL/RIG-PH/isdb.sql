-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jul 09, 2025 at 07:18 AM
-- Server version: 10.4.27-MariaDB
-- PHP Version: 7.4.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `isdb`
--

-- --------------------------------------------------------

--
-- Table structure for table `cart`
--

CREATE TABLE `cart` (
  `id` int(100) NOT NULL,
  `user_id` int(100) NOT NULL,
  `name` varchar(100) NOT NULL,
  `price` int(100) NOT NULL,
  `quantity` int(100) NOT NULL,
  `image` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cart`
--

INSERT INTO `cart` (`id`, `user_id`, `name`, `price`, `quantity`, `image`) VALUES
(66, 2, 'asus rog azoth', 13450, 1, 'Screenshot_2024-10-23_065630-removebg-preview.png'),
(67, 2, 'LENOVO 27', 13800, 2, 'ASUS_ROG_Strix_Scope_II_96_Wireless_Gaming_Keyboard__Black_-removebg-preview-removebg-preview.png');

-- --------------------------------------------------------

--
-- Table structure for table `message`
--

CREATE TABLE `message` (
  `id` int(100) NOT NULL,
  `user_id` int(100) NOT NULL,
  `message` varchar(500) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int(100) NOT NULL,
  `user_id` int(100) NOT NULL,
  `name` varchar(100) NOT NULL,
  `number` varchar(12) NOT NULL,
  `email` varchar(100) NOT NULL,
  `method` varchar(50) NOT NULL,
  `address` varchar(500) NOT NULL,
  `total_products` varchar(1000) NOT NULL,
  `total_price` int(100) NOT NULL,
  `placed_on` varchar(50) NOT NULL,
  `payment_status` varchar(20) NOT NULL DEFAULT 'pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `user_id`, `name`, `number`, `email`, `method`, `address`, `total_products`, `total_price`, `placed_on`, `payment_status`) VALUES
(10, 2, 'Win', '639667066647', 'user@u.ser', 'cash on delivery', '2323, ,  - ', ', Win (1) ', 2, '22-Oct-2024', 'pending'),
(11, 2, 'asasas', '1212', 'a@a', 'credit card', '2121, ,  - ', ', Logitech G733 Lightspeed  (2) ', 18250, '28-Oct-2024', 'completed'),
(14, 5, 'asdsad', '756765', 'user@u.ser', 'cash on delivery', 'dsadasd', ', Razer DeathAdder V3 Pro (1) ', 2543, '16-Jan-2025', 'pending'),
(15, 2, 'fdgfdg', '7567', 'gfxgdf@fset.ytyt', 'cash on delivery', '45345', ', Razer DeathAdder V3 Pro (23) ', 58489, '16-Jan-2025', 'completed'),
(16, 2, 'www', '232323', 'cdcdcds@dede', 'cash on delivery', '123', ', Razer DeathAdder V3 Pro (1) ', 2543, '16-Jan-2025', 'completed');

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `id` int(100) NOT NULL,
  `name` varchar(100) NOT NULL,
  `price` int(100) NOT NULL,
  `image` varchar(100) NOT NULL,
  `category` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`id`, `name`, `price`, `image`, `category`) VALUES
(14, 'Razer Basilisk V3', 2445, 'Razer_Basilisk_V3-removebg-preview.png', 'Mouse'),
(15, 'Razer DeathAdder V3 Pro', 2543, 'Razer_DeathAdder_V3_Pro-removebg-preview.png', 'Mouse'),
(16, 'Corsair Katar Pro XT', 3245, 'Corsair_Katar_Pro_XT-removebg-preview.png', 'Mouse'),
(17, 'Redragon M686 Vampire Elite', 5463, 'Redragon_M686_Vampire_Elite-removebg-preview.png', 'Mouse'),
(18, 'Logitech G502 X Plus', 6546, 'Logitech_G502_X_Plus-removebg-preview.png', 'Mouse'),
(19, 'ASUS ROG Strix Scope (Black)', 7700, 'ASUS_ROG_Strix_Scope_II_96_Wireless_Gaming_Keyboard__Black_-removebg-preview.png', 'Keyboard'),
(20, 'asus rog azoth', 13450, 'Screenshot_2024-10-23_065630-removebg-preview.png', 'Keyboard'),
(21, 'Logitech G733 Lightspeed ', 9125, 'logitech-g733-lightspeed-wireless-gaming-headset-4-removebg-preview.png', 'Headset'),
(22, 'LENOVO 27\" R27Q-30 Legion', 13800, 'ASUS_ROG_Strix_Scope_II_96_Wireless_Gaming_Keyboard__Black_-removebg-preview-removebg-preview.png', 'Monitor');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(100) NOT NULL,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `user_type` varchar(20) NOT NULL DEFAULT 'user'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`, `user_type`) VALUES
(1, 'admin', 'admin@ad.min', '21232f297a57a5a743894a0e4a801fc3', 'admin'),
(2, 'user', 'user@u.ser', 'ee11cbb19052e40b07aac0ca060c23ee', 'user'),
(5, 'userr', 'user@u.serr', 'ee11cbb19052e40b07aac0ca060c23ee', 'user'),
(6, 'Win', 'win@win', '0b08bd98d279b88859b628cd8c061ae0', 'user'),
(7, 'Win2', 'win2@win2', '75240c038beb3bf51802933ca3c12baf', 'user');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cart`
--
ALTER TABLE `cart`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `message`
--
ALTER TABLE `message`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cart`
--
ALTER TABLE `cart`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=68;

--
-- AUTO_INCREMENT for table `message`
--
ALTER TABLE `message`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=23;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(100) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
