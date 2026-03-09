<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Cache;

class AiController extends Controller
{
   public function upload(Request $request)
{
    if (!$request->hasFile('file')) {
        return response()->json([
            'error' => 'No file uploaded'
        ]);
    }

    $file = $request->file('file');

    $response = Http::attach(
        'file',
        file_get_contents($file),
        $file->getClientOriginalName()
    )->post('http://127.0.0.1:8001/upload');

    $data = $response->json();

    Cache::put('dataset', $data, now()->addHours(1));

    return response()->json([
        'status' => 'uploaded',
        'dataset' => $data
    ]);
}

    // public function chat(Request $request)
    // {
    //     $dataset = Cache::get('dataset');

    //     if (!$dataset) {
    //         return response()->json([
    //             'error' => 'No dataset uploaded'
    //         ]);
    //     }

    //     $response = Http::post('http://127.0.0.1:8001/chat', [
    //         'message' => $request->message,
    //         'data' => $dataset
    //     ]);

    //     return $response->json();
    // }
  public function chat(Request $request)
{
    $dataset = Cache::get('dataset');

    if (!$dataset) {
        return response()->json([
            'error' => 'No dataset uploaded'
        ]);
    }

    $response = Http::post('http://127.0.0.1:8001/chat', [
        'message' => $request->message,
        'data' => $dataset
    ]);

    return $response->json();
}
}