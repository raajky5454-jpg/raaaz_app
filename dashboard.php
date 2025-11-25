<?php
include('config.php');
if (!isset($_SESSION['user_id'])) header("Location: login.php");
$user_id = $_SESSION['user_id'];
$user = $conn->query("SELECT * FROM users WHERE id=$user_id")->fetch_assoc();
$history = $conn->query("SELECT * FROM interest_history WHERE user_id=$user_id ORDER BY created_at DESC");
?>
<!DOCTYPE html>
<html>
<head><title>Dashboard</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="container mt-5">
<h2>Welcome, <?= $user['name'] ?></h2>
<p><strong>Balance:</strong> ₹<?= number_format($user['balance'], 2) ?></p>
<a class="btn btn-primary" href="deposit.php">Deposit</a>
<a class="btn btn-danger" href="logout.php">Logout</a>
<h4 class="mt-4">Interest History</h4>
<table class="table table-bordered">
    <tr><th>Amount</th><th>Time</th></tr>
    <?php while ($h = $history->fetch_assoc()): ?>
    <tr><td>₹<?= $h['interest_amount'] ?></td><td><?= $h['created_at'] ?></td></tr>
    <?php endwhile; ?>
</table>
</body>
</html>
