<?php
include('../config.php');
if (!isset($_SESSION['user_id'])) header("Location: login.php");
$user = $conn->query("SELECT * FROM users WHERE id=".$_SESSION['user_id'])->fetch_assoc();
if (!$user['is_admin']) die("Access denied.");
$users = $conn->query("SELECT * FROM users WHERE is_admin=0");
?>
<!DOCTYPE html>
<html>
<head><title>Admin Dashboard</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
<h2>Admin Dashboard</h2>
<table class="table table-bordered">
    <tr><th>Name</th><th>Email</th><th>Balance</th></tr>
    <?php while($u = $users->fetch_assoc()): ?>
    <tr><td><?= $u['name'] ?></td><td><?= $u['email'] ?></td><td>₹<?= $u['balance'] ?></td></tr>
    <?php endwhile; ?>
</table>
<a class="btn btn-danger" href="../logout.php">Logout</a>
</body>
</html>
