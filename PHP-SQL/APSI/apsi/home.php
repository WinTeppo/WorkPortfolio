<?php

include 'config.php';

session_start();

$user_id = $_SESSION['user_id'];

if(!isset($user_id)){
   header('location:login.php');
}

if(isset($_POST['add_to_cart'])){

   $product_name = $_POST['product_name'];
   $product_price = $_POST['product_price'];
   $product_image = $_POST['product_image'];
   $product_quantity = $_POST['product_quantity'];

   $check_cart_numbers = mysqli_query($conn, "SELECT * FROM `cart` WHERE name = '$product_name' AND user_id = '$user_id'") or die('query failed');

   if(mysqli_num_rows($check_cart_numbers) > 0){
      $message[] = 'already added to cart!';
   }else{
      mysqli_query($conn, "INSERT INTO `cart`(user_id, name, price, quantity, image) VALUES('$user_id', '$product_name', '$product_price', '$product_quantity', '$product_image')") or die('query failed');
      $message[] = 'product added to cart!';
   }

}

?>

<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="UTF-8">
   <meta http-equiv="X-UA-Compatible" content="IE=edge">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <title>Apsilogan Atbp. | Welcome! </title>
   <link rel="icon" type="image/x-icon" href="images/apsi.ico">

   <!-- font awesome cdn link  -->
   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">

   <!-- custom css file link  -->
   <link rel="stylesheet" href="css/styles.css">



</head>
<body>
   
<?php include 'header.php'; ?>

<section class="home">
      <div class="top-content">
         <div class="content">
            <h3><br><br><br><br></h3>
         </div>
   </section>



<section class="about">

   <div class="flexs">

      <div class="images">
         <img src="images/menu.jpg" alt="menu">
      </div>

      <div class="contentbout">
         <h3 class="aboutHeading">Apsilogan Atbp.</h3>
         <p class="aboutText">
         Welcome to Apsilugan, where culinary excellence meets warm hospitality. 
         <br>As a family-owned business, we take pride in crafting unforgettable dining experiences for our guests. 
         <br>Nestled in Molino Homes 1, we invite you to savor the essence of our passion for good food and shared moments. 
         <br>Join us at Molino Homes 1 Subdvision for a journey through delectable dishes and genuine hospitality that feels just like home. 
         <br>This stands as a testament to the intersection of tradition and innovation in the culinary world. 
         <br>This thesis explores the dynamic landscape of our restaurant, where generations of family expertise converge to create a unique dining experience.
         </p>
         <a href="menu.php" class="white-btn">Order now</a>
      </div>


   </div>

</section>

<section class="home-contact">

   <div class="content">
      <h3>have any inquiries?</h3>
      <a href="contact.php" class="white-btn">directly message us</a>
   </div>

</section>


<?php include 'footer.php'; ?>

<!-- custom js file link  -->
<script src="js/script.js"></script>

</body>
</html>