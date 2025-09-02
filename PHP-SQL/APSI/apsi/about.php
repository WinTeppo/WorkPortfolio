<?php

include 'config.php';

session_start();

$user_id = $_SESSION['user_id'];

if(!isset($user_id)){
   header('location:login.php');
}

?>

<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="UTF-8">
   <meta http-equiv="X-UA-Compatible" content="IE=edge">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <title>Apsilogan Atbp. | About Us</title>
   <link rel="icon" type="image/x-icon" href="images/apsi.ico">

   <!-- font awesome cdn link  -->
   <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">

   <!-- custom css file link  -->
   <link rel="stylesheet" href="css/styles.css">

</head>
<body>
   
<?php include 'header.php'; ?>

<div class="heading">
   <h3>about us</h3>
   <p> <a href="home.php">home</a> / about </p>
</div>

<section class="aboutus">

   <div class="flex">

   <div class="imagepro">
            <img src="images/burgos.png">
         </div>

         <div class="content">
            <h3>John Carlo Burgos</h3>
            <p>A programming student who likes to create new things, <br>likes to take photos of things, </br>and to spread positivity throughout photography.</p>
         </div>

      </div>
      <div class="flex">

         <div class="content">
            <h3>Loraine Medina</h3>
            <p>"Bulaga" </br> </p>
         </div>

         <div class="imagepro">
            <img src="images/medina.png">
         </div>

      </div>
      <div class="flex">

         <div class="imagepro">
            <img src="images/sandiego.png">
         </div>

         <div class="content">
            <h3>Rowena Andrea San Diego</h3>
            <p>A woman who is into love & hate situation </br> about studying mathematical numbers.</p>
         </div>

      </div>
      <div class="flex">

         <div class="content">
            <h3>John Godwin Tejuco</h3>
            <p>A single, twenty year old lad that likes to help others,
            </br> and to give everyone hope when there is none.</p>
         </div>

         <div class="imagepro">
            <img src="images/tejuco.png">
         </div>

   </div>

</section>







<?php include 'footer.php'; ?>

<!-- custom js file link  -->
<script src="js/script.js"></script>

</body>
</html>